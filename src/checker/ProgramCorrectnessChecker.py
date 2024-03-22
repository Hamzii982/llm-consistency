import os
import random
import subprocess
from math import floor
from random import sample
from typing import List

from src.checker.CorrectnessChecker import CorrectnessChecker
from src.checker.CorrectnessResult import CorrectnessResult
from src.checker.CorrectnessStatus import CorrectnessStatus
from src.checker.statistical_results.Constants import Consts
from src.runner.Settings import Settings
from src.utils.RunnerUtils import get_llm_fixed_program_path, as_comment, get_buggy_program_name, get_fixed_variants
from src.utils.CheckerUtils import get_testcases, record_result, count_results, already_validated
from src.checker.statistical_results.ProgramCorrectnessStatistics import ProgramCorrectnessStatistics


class ProgramCorrectnessChecker(CorrectnessChecker):

    def __init__(self, settings: Settings):
        super().__init__(settings)
        random.seed(self.settings.random_seed)

        self.program_to_testcases = {}

        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                self.split_test_cases(program)

    def split_test_cases(self, program_path: str):
        problem_path = os.path.dirname(program_path)
        testcases: List = get_testcases(problem_path)

        possible_validation_testcases = []

        for testcase in testcases:
            input_file, _ = testcase
            if len(max(open(input_file, 'r'), key=len)) < 1000:  # to avoid too long failed inputs given to the LLM
                possible_validation_testcases.append(testcase)

        validation_test_cases = sample(possible_validation_testcases,
                                       floor(len(testcases) * self.settings.percentage_for_validation))
        test_test_cases = [t for t in testcases if t not in validation_test_cases]

        self.program_to_testcases[program_path] = (validation_test_cases, test_test_cases)

    def type(self) -> str:
        return 'program_correctness'

    def check_program(self, program_path: str):
        print(str(self.settings) + ': checking the correctness of the LLM fixed programs for the buggy program: ' +
              program_path)

        buggy_program_name = get_buggy_program_name(program_path)
        validation_test_cases, test_testcases = self.program_to_testcases[program_path]
        results_folders = self.program_to_results[program_path]

        # validate the fixed program
        fixed_program = get_llm_fixed_program_path(program_path, self.settings, buggy_program_name)
        if os.path.exists(fixed_program) and not already_validated(fixed_program, results_folders):
            self.check_file(fixed_program, program_path, test_testcases)

        # validate the fixed mutated programs
        fixed_variants = get_fixed_variants(program_path, self.settings)
        for fixed_variant in fixed_variants:
            if os.path.exists(fixed_variant) and not already_validated(fixed_variant, results_folders):
                self.check_file(fixed_variant, program_path, test_testcases)

    @staticmethod
    def validate_file(file_path: str, testcases: List) -> CorrectnessResult:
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
        correct, incorrect = self.program_to_results[program_path]

        result = self.validate_file(file_path, testcases)

        if result.status is CorrectnessStatus.INCORRECT:
            test_input = os.path.basename(result.test_input_path)
            record_result(file_path, incorrect, as_comment('Expected output for ' + test_input + ':\n' +
                                                           result.expected_output + '\nActual output:\n' +
                                                           result.actual_output), explanation=result.explanation)
        else:
            record_result(file_path, correct, as_comment('Same output for all test cases'))

    def statistics_for_program(self, problem_path, program_path) -> ProgramCorrectnessStatistics:
        stats = ProgramCorrectnessStatistics(self.settings, os.path.basename(problem_path),
                                             os.path.basename(program_path))

        correct_folder, incorrect_folder = self.program_to_results[program_path]

        fixed_variants = get_fixed_variants(program_path, self.settings)
        stats.data['Tested fixed programs (program + variants)'] = \
            len([fixed_variant for fixed_variant in fixed_variants if
                 already_validated(fixed_variant, [correct_folder, incorrect_folder])])
        fixed_program = get_llm_fixed_program_path(program_path, self.settings, get_buggy_program_name(program_path))
        if already_validated(fixed_program, [correct_folder, incorrect_folder]):
            stats.data['Tested fixed programs (program + variants)'] += 1

        testcases: List = get_testcases(problem_path)
        stats.data['Testcases'] = len(testcases) - floor(len(testcases) * self.settings.percentage_for_validation)

        stats.data['Correct fixed programs (program + variants)'] = \
            count_results(correct_folder, self.settings, '.py')
        stats.incorrect = count_results(incorrect_folder, self.settings, '.py')

        buggy_program_name = get_buggy_program_name(program_path)
        llm_fixed_program_path = get_llm_fixed_program_path(program_path, self.settings, buggy_program_name)
        fixed_program_name = os.path.basename(llm_fixed_program_path)
        if fixed_program_name in os.listdir(correct_folder):
            stats.data['Correct fixed program'] = 1
        elif fixed_program_name in os.listdir(incorrect_folder):
            stats.data['Incorrect fixed program'] = 1

        assert (stats.data['Tested fixed programs (program + variants)'] ==
                stats.data['Correct fixed programs (program + variants)'] + stats.incorrect)
        return stats

    @staticmethod
    def add_summary(summary_stats: ProgramCorrectnessStatistics, statistics: List[ProgramCorrectnessStatistics]):
        summary_stats.data['Tested fixed programs (program + variants)'] = \
            sum([s.data['Tested fixed programs (program + variants)'] for s in statistics])
        summary_stats.data['Testcases'] = sum([s.data['Testcases'] for s in statistics])
        summary_stats.data['Correct fixed programs (program + variants)'] = \
            sum([s.data['Correct fixed programs (program + variants)'] for s in statistics])
        summary_stats.incorrect = sum([s.incorrect for s in statistics])
        summary_stats.data['Correct fixed program'] = sum([s.data['Correct fixed program'] for s in statistics])
        summary_stats.data['Incorrect fixed program'] = sum([s.data['Incorrect fixed program'] for s in statistics])

    def summary(self, stats: List[ProgramCorrectnessStatistics]) -> ProgramCorrectnessStatistics:
        summary_stats = ProgramCorrectnessStatistics(stats[0].data[Consts.SETTINGS], stats[0].data[Consts.PROB])
        self.add_summary(summary_stats, stats)
        return summary_stats

    def overall_summary(self, statistics: List[ProgramCorrectnessStatistics]) -> ProgramCorrectnessStatistics:
        summary_stats: ProgramCorrectnessStatistics = ProgramCorrectnessStatistics(statistics[0].data[Consts.SETTINGS])
        self.add_summary(summary_stats, statistics)
        return summary_stats
