import os
import subprocess

from src.llm.LanguageModel import LanguageModel
from src.utils.FileUtils import create_folder
from src.utils.ValidatorUtils import get_testcases, all_files_for_model, record_result, count_results, as_comment
from src.validator.Validator import Validator
from src.validator.statistics.CorrectnessStatistics import CorrectnessStatistics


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
                test_input_path, test_output_path = testcase
                print('Checking ' + program + ' on ' + test_input_path)
                with open(test_input_path, 'r') as test_input_file:
                    input_data, temp = os.pipe()
                    os.write(temp, bytes(test_input_file.read(), 'utf-8'))
                    os.close(temp)
                    with open(test_output_path, 'r') as output_file:
                        expected_output: str = output_file.read().strip()
                        try:
                            output = subprocess.check_output(['python3', program], stdin=input_data,
                                                             stderr=subprocess.STDOUT, timeout=2)
                            # get just the last printed value
                            actual_output = output.decode('utf-8').split('\n')[-2].strip()
                            if actual_output == expected_output:
                                record_result(program, self.correct, self.llm.model,
                                              as_comment('Output:\n' + expected_output))
                            else:
                                record_result(program, self.incorrect, self.llm.model,
                                              as_comment('Expected output:\n' + expected_output),
                                              as_comment('Actual output:\n' + actual_output))
                        except subprocess.TimeoutExpired:
                            record_result(program, self.incorrect, self.llm.model, expected_output, 'None', 'timeout')
                        except subprocess.CalledProcessError as e:
                            print(e.output)

    def statistics_for_program(self, problem_path, program_path) -> CorrectnessStatistics:
        stats = CorrectnessStatistics(self.llm.model, os.path.basename(problem_path), os.path.basename(program_path))
        stats.tested_programs = len(all_files_for_model([os.path.join(program_path, 'consistent'),
                                                         os.path.join(program_path, 'inconsistent'),
                                                         os.path.join(program_path, 'unknown')], self.llm.model))
        stats.correct = count_results(program_path, 'correct', self.llm.model)
        stats.incorrect = count_results(program_path, 'incorrect', self.llm.model)
        assert(stats.tested_programs == stats.correct + stats.incorrect)
        return stats

    def summary(self, statistics: [CorrectnessStatistics]) -> CorrectnessStatistics:
        summary_stats = CorrectnessStatistics(statistics[0].model, statistics[0].problem)
        summary_stats.tested_programs = sum([s.tested_programs for s in statistics])
        summary_stats.correct = sum([s.correct for s in statistics])
        summary_stats.incorrect = sum([s.incorrect for s in statistics])
        return summary_stats
