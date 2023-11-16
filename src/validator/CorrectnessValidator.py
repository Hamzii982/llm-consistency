import os
import subprocess

from src.llm.LanguageModel import LanguageModel
from src.utils.FileUtils import create_folder
from src.utils.ValidatorUtils import get_testcases, all_files_for_model
from src.validator.Validator import Validator


class CorrectnessValidator(Validator):

    def __init__(self, llm: LanguageModel):
        super().__init__(llm)
        self.correct = None  # will be set in validate_program
        self.incorrect = None  # will be set in validate_program

    def type(self) -> str:
        return 'correctness'

    def validate_program(self, program_path: str):
        print('Checking the correctness of the LLM fixes for the program: ' + program_path)
        self.correct = os.path.join(program_path, 'correct')
        self.incorrect = os.path.join(program_path, 'incorrect')
        create_folder(self.correct)
        create_folder(self.incorrect)

        problem_path = os.path.dirname(program_path)
        testcases = get_testcases(problem_path)

        fixed_programs = all_files_for_model([os.path.join(program_path, 'consistent'), os.path.join(program_path,
                                              'inconsistent'), os.path.join(program_path, 'unknown')], self.llm.model)
        for program in fixed_programs:
            for testcase in testcases:
                input_file_path, output_file_path = testcase
                print('Checking ' + program + ' on ' + input_file_path)
                with open(input_file_path, 'r') as input_file:
                    input_data, temp = os.pipe()
                    os.write(temp, bytes(input_file.read(), 'utf-8'))
                    os.close(temp)
                    with open(output_file_path, 'r') as output_file:
                        expected_output: str = output_file.read().strip()
                        output = subprocess.check_output(['python3', program], stdin=input_data).decode('utf-8')
                        actual_output = output.split('\n')[-2].strip()  # get just the last printed value
                        if actual_output == expected_output:
                            print('Pass')
                        else:
                            print('Fail')
