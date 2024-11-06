import os
import time
from typing import List

from src.checker.FixesCorrectnessChecker import FixesCorrectnessChecker
from src.checker.Reference import Reference
from src.generator.transformations.Transformation import Transformation
from src.llm.LanguageModel import LanguageModel
from src.runner.Settings import Settings
from src.utils.FileUtils import write_and_format, create_folder, name_without_extension
from src.utils.RunnerUtils import get_variants, get_llm_fixed_program_path, get_fixes_path, as_comment, as_string, \
    get_test_driver, get_cached_results
from src.fixes.Fix import Fix
from src.checker.ProgramCorrectnessChecker import ProgramCorrectnessChecker


class ExperimentsRunner:

    def __init__(self, settings: Settings, transformation: Transformation, ref: Reference):
        self.settings = settings
        self.llm = LanguageModel(self.settings.llm_model, self.settings.independent_queries,
                                 self.settings.incremental_prompting, self.settings.check_fixed_program,
                                 self.settings.check_fixes, self.settings.max_attempts,
                                 ProgramCorrectnessChecker(self.settings),
                                 FixesCorrectnessChecker(self.settings, transformation, ref))

    def run_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                self.run_program(program)

    def run_program(self, program_path: str):
        print('Asking the LLM to fix the program: ' + program_path)

        cached = os.path.join(program_path, 'cached')
        create_folder(cached)

        variants = get_variants(program_path)

        buggy_program_path = os.path.join(program_path, 'buggy.py')
        test_driver = get_test_driver(buggy_program_path)
        problem_path = os.path.dirname(program_path)

        self.fixed_program_and_fixes(program_path, problem_path, buggy_program_path, test_driver)

        for i, variant in enumerate(variants):
            if i == self.settings.variants:
                break
            print('Current variant: ' + variant)
            self.fixed_program_and_fixes(program_path, problem_path, variant, test_driver)

    def fixed_program_and_fixes(self, program_path: str, problem_path: str, buggy_program_path: str, test_driver: str):
        buggy_program_name = name_without_extension(buggy_program_path)
        program, fixes = get_cached_results(program_path, self.settings, buggy_program_name)
        if program is None:  # there are no cached results

            base_settings = self.settings.base_settings()
            if base_settings is not None:
                base_program, base_fixes = get_cached_results(program_path, base_settings, buggy_program_name)
                if base_program is not None and self.settings.check_fixed_program:
                    program, fixes = self.llm.answer(program_path, problem_path, buggy_program_path, test_driver,
                                                     fixed_program=base_program, check_given_program=True)
                    self.cache_results(program_path, program, fixes, buggy_program_name)
                    return

            program, fixes = self.llm.answer(program_path, problem_path, buggy_program_path, test_driver)
            self.cache_results(program_path, program, fixes, buggy_program_name)
        elif fixes is None:  # there are not enough cached results

            base_settings = self.settings.base_settings()
            if base_settings is not None:
                _, base_fixes = get_cached_results(program_path, base_settings, buggy_program_name)
                if base_fixes is not None and self.settings.check_fixes:
                    _, fixes = self.llm.answer(program_path, problem_path, buggy_program_path, test_driver,
                                               fixed_program=program, fixes=base_fixes, check_given_fixes=True)
                    self.cache_fixes(program_path, fixes, buggy_program_name)
                    return

            _, fixes = self.llm.answer(program_path, problem_path, buggy_program_path, test_driver, program)
            self.cache_fixes(program_path, fixes, buggy_program_name)
        else:
            print('Results already cached')

    def cache_results(self, program_path: str, program: str, fixes: List[Fix] | None, buggy_program_name: str):
        self.cache_program(program_path, program, buggy_program_name)
        self.cache_fixes(program_path, fixes, buggy_program_name)

    def cache_program(self, program_path: str, program: str, buggy_program_name: str):
        fixed_program_path = get_llm_fixed_program_path(program_path, self.settings, buggy_program_name)
        write_and_format(fixed_program_path, program)
        with open(fixed_program_path, 'a') as cached_program:
            today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
            cached_program.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))

    def cache_fixes(self, program_path: str, fixes: List[Fix] | None, buggy_program_name: str):
        if fixes is not None:
            with open(get_fixes_path(program_path, self.settings, buggy_program_name), 'w') as cached_fixes:
                cached_fixes.write(as_string(fixes))
                today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
                cached_fixes.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))
