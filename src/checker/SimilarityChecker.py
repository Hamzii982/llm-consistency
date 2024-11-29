import os
import shutil

from Levenshtein import distance

from src.checker.Reference import Reference
from src.checker.statistics.Constants import Consts
from src.generator.transformations.InvalidTransformationError import InvalidTransformationError
from src.generator.transformations.Transformation import Transformation
from src.runner.Settings import Settings
from src.utils.FileUtils import name_without_extension, get_file_content
from src.utils.RunnerUtils import get_fixed_program_path, as_comment, get_buggy_program_name, get_fixed_variants, \
    llm_fixed_program_path, get_variants, get_buggy_program_path
from src.utils.CheckerUtils import get_edit_distance, already_validated, get_master_solution_path, \
    already_has_edit_distance
from src.checker.Checker import Checker
from src.checker.statistics.SimilarityStatistics import SimilarityStatistics


class SimilarityChecker(Checker):

    def __init__(self, settings: Settings, transformation: Transformation):
        super().__init__(settings)
        self.tran = transformation

    def check_program(self, program_path: str):
        print(str(self.settings) + ': computing the edit distance between the LLM fixed program and the ' +
              str(self.settings.similarity_reference) + ' for: ' + program_path)

        reference_program: str = None
        match self.settings.similarity_reference:
            case Reference.MANUALLY_WRITTEN_SOLUTION:
                reference_program = get_file_content(get_master_solution_path(program_path), remove_final_comments=True)
            case Reference.BUGGY_PROGRAM:
                reference_program = get_file_content(get_buggy_program_path(program_path), remove_final_comments=True)

        # validate the LLM fixed program
        fixed_program_path = llm_fixed_program_path(program_path, self.settings)
        self.check_file(reference_program, fixed_program_path)

        # validate the fixed mutated programs
        variants = get_variants(program_path)
        for variant in variants:
            fixed_variant = get_fixed_program_path(program_path, self.settings, name_without_extension(variant))
            match self.settings.similarity_reference:
                case Reference.MANUALLY_WRITTEN_SOLUTION:
                    try:
                        fixed_program = self.tran.apply_to_program(reference_program, variant)
                    except InvalidTransformationError:
                        fixed_program = reference_program
                    self.check_file(fixed_program, fixed_variant)
                case Reference.BUGGY_PROGRAM:
                    self.check_file(get_file_content(variant, remove_final_comments=True), fixed_variant)

    def check_file(self, reference_program: str, fixed_program_path: str):
        if os.path.exists(fixed_program_path) and \
                not already_has_edit_distance(fixed_program_path, self.settings.similarity_reference):
            fixed_program: str = get_file_content(fixed_program_path, remove_final_comments=True)
            if fixed_program.startswith('# Impossible') or reference_program.startswith('# Impossible'):
                print('Cannot compute the edit distance for the program: ' + fixed_program_path)
                edit_distance = float('nan')
            else:
                print('Computing the edit distance for the program: ' + fixed_program_path)
                edit_distance = distance(fixed_program, reference_program)
            with open(fixed_program_path, 'a') as fixed_program_file:
                fixed_program_file.write(as_comment('Edit distance to ' + str(self.settings.similarity_reference) +
                                                    ': ' + str(edit_distance)))

    def type(self) -> str:
        return 'similarity_' + str(self.settings.similarity_reference)

    @staticmethod
    def remove_edit_distance(program_path: str, file_path: str):
        tmp = os.path.join(program_path, 'tmp.py')
        with open(file_path, "r") as input_file:
            lines = input_file.readlines()
        with open(tmp, "w") as output_file:
            for line in lines:
                if not line.startswith('# Edit distance'):
                    output_file.write(line)
        shutil.move(tmp, file_path)

    def delete_results(self):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                fixed_program_path = llm_fixed_program_path(program, self.settings)
                if os.path.exists(fixed_program_path):
                    self.remove_edit_distance(program, fixed_program_path)

                fixed_variants = get_fixed_variants(program, self.settings)
                for fixed_variant in fixed_variants:
                    if os.path.exists(fixed_variant):
                        self.remove_edit_distance(program, fixed_variant)

    def statistics_for_program(self, problem_path, program_path) -> SimilarityStatistics:
        stats = SimilarityStatistics(self.settings, os.path.basename(problem_path), os.path.basename(program_path))

        cached_folder = os.path.join(program_path, 'cached')
        fixed_variants = get_fixed_variants(program_path, self.settings)
        stats.data[Consts.TESTED_PROGS] = len([fixed_variant for fixed_variant in fixed_variants if
                                               already_validated(fixed_variant, [cached_folder])])
        buggy_program_name = get_buggy_program_name(program_path)
        fixed_program = get_fixed_program_path(program_path, self.settings, buggy_program_name)
        if already_validated(fixed_program, [cached_folder]):
            stats.data[Consts.TESTED_PROGS] += 1
            stats.data[Consts.DISTANCE_PROG] = get_edit_distance(fixed_program, self.settings.similarity_reference)

        for fixed_variant in fixed_variants:
            if os.path.exists(fixed_variant):
                stats.data[Consts.DISTANCE_VARIANTS].append(get_edit_distance(fixed_variant,
                                                                              self.settings.similarity_reference))
        return stats
