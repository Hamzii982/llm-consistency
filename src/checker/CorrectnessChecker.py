import os
import subprocess
from abc import ABC
from typing import List

from src.checker.Checker import Checker
from src.checker.CorrectnessResult import CorrectnessResult
from src.checker.CorrectnessStatus import CorrectnessStatus
from src.runner.Settings import Settings
from src.utils.CheckerUtils import impossible, record_result
from src.utils.FileUtils import create_folder
from src.utils.RunnerUtils import as_comment


class CorrectnessChecker(Checker, ABC):

    def __init__(self, settings: Settings):
        super().__init__(settings)
        self.program_to_results = {}

    def create_results_folders(self, program_path: str):
        correct = os.path.join(program_path, 'correct', self.reference_folder())
        incorrect = os.path.join(program_path, 'incorrect', self.reference_folder())
        no_program = os.path.join(program_path, 'no_program', self.reference_folder())
        create_folder(correct)
        create_folder(incorrect)
        create_folder(no_program)
        self.program_to_results[program_path] = (correct, incorrect, no_program)

    def reference_folder(self) -> str:
        return ''

    @staticmethod
    def validate_file(file_path: str, testcases: List) -> CorrectnessResult:
        if impossible(file_path):
            return CorrectnessResult(CorrectnessStatus.NO_PROGRAM)

        for testcase in testcases:
            test_input_path, test_output_path = testcase
            test_input = os.path.basename(test_input_path)
            print('Checking ' + file_path + ' on ' + test_input)
            with open(test_input_path, 'r') as test_input_file:
                with open(test_output_path, 'r') as output_file:
                    expected_output: str = output_file.read().strip()
                    try:
                        output = subprocess.check_output(['python3', file_path], stdin=test_input_file,
                                                         stderr=subprocess.STDOUT, timeout=2)
                        # get just the last printed value
                        split_output = output.decode('utf-8').split('\n')
                        actual_output = split_output[-2].strip()
                        if actual_output != expected_output:
                            return CorrectnessResult(CorrectnessStatus.INCORRECT, expected_output, actual_output,
                                                     test_input_path)
                    except subprocess.TimeoutExpired:
                        return CorrectnessResult(CorrectnessStatus.INCORRECT, expected_output, '',
                                                 test_input_path, explanation='timeout')
                    except subprocess.CalledProcessError as e:
                        error_message = e.output.decode('utf-8')
                        if 'line' in error_message:
                            error_message = error_message[error_message.rindex('line'):]
                        return CorrectnessResult(CorrectnessStatus.INCORRECT, expected_output, '', test_input_path,
                                                 explanation=error_message)
        return CorrectnessResult(CorrectnessStatus.CORRECT)

    def check_file(self, file_path, program_path, testcases):
        correct, incorrect, no_program = self.program_to_results[program_path]

        result = self.validate_file(file_path, testcases)

        match result.status:
            case CorrectnessStatus.INCORRECT:
                test_input = os.path.basename(result.test_input_path)
                record_result(file_path, incorrect, as_comment('Expected output for ' + test_input + ':\n' +
                                                               result.expected_output + '\nActual output:\n' +
                                                               result.actual_output), explanation=result.explanation)
            case CorrectnessStatus.CORRECT:
                record_result(file_path, correct, as_comment('Same output for all test cases'))
            case CorrectnessStatus.NO_PROGRAM:
                record_result(file_path, no_program, as_comment('Validation is not applicable'))
