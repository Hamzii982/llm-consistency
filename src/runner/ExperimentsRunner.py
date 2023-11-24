import os
import time
from typing import List

from src.runner.Settings import Settings
from src.utils.FileUtils import write_and_format, create_folder, get_result_file_content
from src.utils.RunnerUtils import get_variants, get_fixed_program_path, get_fixes_path, get_fixes, as_comment, \
    as_string, get_test_driver, index_driver_code
from src.fixes.Fix import Fix


class ExperimentsRunner:

    def __init__(self, settings: Settings):
        self.settings = settings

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
        program, fixes = self.get_cached_results(program_path)
        if program is None and fixes is None:  # there are no cached results
            program, fixes = self.settings.llm.answer(problem_path, buggy_program_path)
            if index_driver_code(program) == -1:
                program += '\n\n' + test_driver
            self.cache_results(program_path, program, fixes)

        elif program is not None and fixes is None:  # there are no cached fixes
            conv = self.settings.llm.conversation_prompt_repair(problem_path, buggy_program_path)
            fixes = self.settings.llm.answer_fixes(conv, program)
            self.cache_fixes(program_path, fixes)

    def get_cached_program(self, program_path: str) -> str | None:
        fixed_program_path = get_fixed_program_path(program_path, self.settings)
        return get_result_file_content(fixed_program_path)

    def get_cached_fixes(self, program_path: str) -> List[Fix] | None:
        fixes_path = get_fixes_path(program_path, self.settings)
        fixes_file_content = get_result_file_content(fixes_path)
        if fixes_file_content is None:
            return None
        return get_fixes(fixes_file_content, self.settings.check_fixes)

    def get_cached_results(self, program_path: str) -> (str | None, List[Fix] | None):
        fixed_solution_class = self.get_cached_program(program_path)
        fixes = self.get_cached_fixes(program_path)
        return fixed_solution_class, fixes

    def cache_results(self, program_path: str, program: str, fixes: List[Fix] | None):
        self.cache_program(program_path, program)
        self.cache_fixes(program_path, fixes)

    def cache_program(self, program_path: str, program: str):
        fixed_program_path = get_fixed_program_path(program_path, self.settings)
        write_and_format(fixed_program_path, program)
        with open(fixed_program_path, 'a') as cached_program:
            today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
            cached_program.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))

    def cache_fixes(self, program_path: str, fixes: List[Fix] | None):
        if fixes:
            with open(get_fixes_path(program_path, self.settings), 'w') as cached_fixes:
                cached_fixes.write(as_string(fixes))
                today = time.strftime("%d/%m/%Y - %H:%M:%S", time.gmtime())
                cached_fixes.write('\n\n' + as_comment('Result cached on: ' + today + ' GMT'))
