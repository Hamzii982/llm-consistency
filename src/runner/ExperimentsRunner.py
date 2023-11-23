import os

from src.runner.Settings import Settings
from src.utils.ValidatorUtils import get_variants, count_all_results


class ExperimentsRunner:

    def __init__(self,  settings: Settings):
        self.settings = settings

    def run_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                self.run_program(program)

    def run_program(self, program_path: str):
        print('Asking the LLM to fix the program: ' + program_path)

        variants = get_variants(program_path)

        if count_all_results(program_path, self.settings.llm.model) == len(variants):
            print('Already considered all the variants')
            return

        buggy_program_path = os.path.join(program_path, 'buggy.py')
        problem_path = os.path.dirname(program_path)

        initial_program, initial_fixes = self.settings.llm.get_cached_results(program_path)
        if initial_program is None and initial_fixes is None:  # there are no cached results
            initial_program, initial_fixes = self.settings.llm.answer(problem_path, buggy_program_path)
            self.settings.llm.cache_results(program_path, initial_program, initial_fixes)

        elif initial_program is not None and initial_fixes is None:  # there are no cached fixes
            conv = self.settings.llm.conversation_prompt_repair(problem_path, buggy_program_path)
            initial_fixes = self.settings.llm.answer_fixes(conv, initial_program)
            self.settings.llm.cache_fixes(program_path, initial_fixes)

        for variant in variants:

            print('Current variant: ' + variant)

            mutated_program, mutated_fixes = self.settings.llm.answer(problem_path, variant)
            self.settings.llm.cache_results(program_path, mutated_program, mutated_fixes)
