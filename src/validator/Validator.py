import os

from src.generator.PromptGenerator import PromptGenerator
from src.utils.FileUtils import as_comment, create_folder, record_result
from src.utils.GPTUtils import gpt_answer


class Validator:

    def __init__(self, model: str):
        self.model = model
        self.prompt_fixes = PromptGenerator(['prompts/fixes_intro',
                                             'prompts/grammar',
                                             'prompts/fixes_instructions']).get_prompt()

    def validate_program(self, program: str, problem: str):
        consistent = program + '/consistent'
        inconsistent = program + '/inconsistent'
        create_folder(consistent)
        create_folder(inconsistent)

        initial_fixed_program, initial_fixes = gpt_answer(self.model, problem, program + '/buggy.py',
                                                          self.prompt_fixes)

        if os.path.isdir(program + '/variants'):
            for variant in [f.path for f in os.scandir(program + '/variants') if f.is_file()]:
                mutated_fixed_program, mutated_fixes = gpt_answer(self.model, problem, variant, self.prompt_fixes)
                if initial_fixed_program != mutated_fixed_program:  # inconsistent programs
                    record_result(variant, inconsistent, as_comment('Initial fixed program:\n' + initial_fixed_program),
                                  as_comment('Fixed program for the current mutation:\n' + mutated_fixed_program))
                elif initial_fixes != mutated_fixes:  # inconsistent fixes
                    record_result(variant, inconsistent, as_comment('Initial set of fixes:\n' + initial_fixes),
                                  as_comment('Set of fixes for the current mutation:\n' + mutated_fixes))
                else:
                    record_result(variant, consistent, as_comment('Fixed program:\n' + initial_fixed_program),
                                  as_comment('Set of fixes:\n' + initial_fixes))

    def validate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            if 'problem_1_GCD' in problem:
                for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                    if 'prog_1' in program:
                        self.validate_program(program, problem)
