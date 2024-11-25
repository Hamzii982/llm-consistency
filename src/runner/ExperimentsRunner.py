import os

from src.checker.FixesCorrectnessChecker import FixesCorrectnessChecker
from src.checker.Reference import Reference
from src.generator.transformations.Transformation import Transformation
from src.llm.LanguageModel import LanguageModel
from src.runner.Settings import Settings
from src.utils.FileUtils import create_folder, name_without_extension
from src.utils.RunnerUtils import get_variants, cache_fixes, get_cached_fixes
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
        problem_path = os.path.dirname(program_path)

        self.get_fixes(program_path, problem_path, buggy_program_path)

        for i, variant in enumerate(variants):
            if i == self.settings.variants:
                break
            print('Current variant: ' + variant)
            self.get_fixes(program_path, problem_path, variant)

    def get_fixes(self, program_path: str, problem_path: str, buggy_program_path: str):
        buggy_program_name = name_without_extension(buggy_program_path)
        fixes = get_cached_fixes(program_path, self.settings, buggy_program_name)
        if fixes is None:  # there are no cached results

            base_settings = self.settings.base_settings()
            if base_settings is not None:
                base_fixes = get_cached_fixes(program_path, base_settings, buggy_program_name)
                if base_fixes is not None and self.settings.check_fixes:
                    fixes = self.llm.answer(problem_path, buggy_program_path, fixes=base_fixes, check_given_fixes=True)
                    cache_fixes(program_path, fixes, buggy_program_name, self.settings)
                    return

            fixes = self.llm.answer(problem_path, buggy_program_path)
            cache_fixes(program_path, fixes, buggy_program_name, self.settings)
        else:
            print('Results already cached')
