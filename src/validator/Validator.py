import os

from src.generator.PromptGenerator import PromptGenerator
from src.utils import FileUtils, GPTUtils


class Validator:

    def __init__(self, model):
        self.model = model
        self.prompt_fixes = PromptGenerator(['prompts/fixes_intro',
                                             'prompts/grammar',
                                             'prompts/fixes_instructions']).get_prompt()

    def validate_program(self, program, problem):
        consistent_results_folder = program + '/consistent'
        inconsistent_results_folder = program + '/inconsistent'
        FileUtils.create_folder(consistent_results_folder)
        FileUtils.create_folder(inconsistent_results_folder)

        initial_fixed_program, initial_fixes = GPTUtils.ask_gpt(self.model, problem, program + '/buggy.py',
                                                                self.prompt_fixes)

        if os.path.isdir(program + '/variants'):
            for variant in [f.path for f in os.scandir(program + '/variants') if f.is_file()]:
                mutated_fixed_program, mutated_fixes = GPTUtils.ask_gpt(self.model, problem, variant, self.prompt_fixes)
                if initial_fixed_program != mutated_fixed_program:  # inconsistent programs
                    FileUtils.move_variant_to_folder(variant, inconsistent_results_folder)
                elif initial_fixes != mutated_fixes:  # inconsistent fixes
                    FileUtils.move_variant_to_folder(variant, inconsistent_results_folder)
                else:
                    FileUtils.move_variant_to_folder(variant, consistent_results_folder)

    def validate_all(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            if 'problem_1_GCD' in problem:
                for program in [f.path for f in os.scandir(problem) if f.is_dir()]:
                    if 'prog_1' in program:
                        self.validate_program(program, problem)
