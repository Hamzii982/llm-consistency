import os
import time
from typing import List

from src.llm.LanguageModel import LanguageModel
from src.runner.Settings import Settings
from src.utils.FileUtils import write_and_format, create_folder, name_without_extension, delete_file
from src.utils.RunnerUtils import get_variants, get_llm_fixed_program_path, get_fixes_path, as_comment, as_string, \
    get_test_driver, index_start_driver_code, get_cached_results, rename_results_for_settings, files_for_settings, \
    copy_results_for_settings
from src.fixes.Fix import Fix
from src.checker.ProgramCorrectnessChecker import ProgramCorrectnessChecker


class ExperimentsRunner:

    def __init__(self, settings: Settings):
        self.settings = settings
        self.llm = LanguageModel(self.settings.llm_model, self.settings.independent_queries,
                                 self.settings.incremental_prompting, self.settings.check_fixed_program,
                                 self.settings.check_fixes, self.settings.max_attempts,
                                 ProgramCorrectnessChecker(self.settings))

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

        for variant in variants:
            print('Current variant: ' + variant)
            self.fixed_program_and_fixes(program_path, problem_path, variant, test_driver)

    def fixed_program_and_fixes(self, program_path: str, problem_path: str, buggy_program_path: str, test_driver: str):
        buggy_program_name = name_without_extension(buggy_program_path)
        program, fixes = get_cached_results(program_path, self.settings, buggy_program_name)
        if program is None and fixes is None:  # there are no cached results
            program, fixes = self.llm.answer(program_path, problem_path, buggy_program_path, test_driver)
            if index_start_driver_code(program) == -1:
                program += '\n\n\n' + test_driver
            self.cache_results(program_path, program, fixes, buggy_program_name)

        elif program is not None and fixes is None:  # there are no cached fixes
            conv = self.llm.conversation_prompt_repair(problem_path, buggy_program_path)
            fixes = self.llm.answer_fixes(conv, program)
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

    def rename_cached_results(self, new_settings: Settings):
        rename_results_for_settings('cached', self.settings, new_settings)

    def copy_cached_results(self, new_settings: Settings, extension: str):
        copy_results_for_settings('cached', self.settings, new_settings, extension)

    def delete_cached_results(self, extension: str):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                for file in files_for_settings(os.path.join(program, 'cached'), self.settings, [extension]):
                    delete_file(file)
