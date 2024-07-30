from typing import List

import openai

from src.checker.Checker import Checker
from src.checker.FixesCorrectnessChecker import FixesCorrectnessChecker
from src.checker.Reference import Reference
from src.checker.statistics.Overview import Overview
from src.generator.VariantGenerator import VariantGenerator
from src.generator.transformations.InsertPrint import InsertPrint
from src.generator.transformations.Transformation import Transformation
from src.runner.ExperimentsRunner import ExperimentsRunner
from src.runner.Settings import Settings
from src.checker.ConsistencyChecker import ConsistencyChecker
from src.checker.ProgramCorrectnessChecker import ProgramCorrectnessChecker
from src.checker.SimilarityChecker import SimilarityChecker
from src.utils.CheckerUtils import collect_overall_statistics

openai.api_key_path = 'api_key'


def generate(generator: VariantGenerator):
    generator.delete_all()
    generator.generate_all()


def run(settings: List[Settings], transformation: Transformation):
    for some_settings in settings:
        runner: ExperimentsRunner = ExperimentsRunner(some_settings, transformation)
        runner.run_all()


def check_consistency(settings: List[Settings], transformation: Transformation):
    for some_settings in settings:
        consistency_checker: ConsistencyChecker = ConsistencyChecker(some_settings, transformation)
        consistency_checker.check_all()
        consistency_checker.collect_statistics()


def check_program_correctness(settings: List[Settings]):
    for some_settings in settings:
        program_correctness_checker: ProgramCorrectnessChecker = ProgramCorrectnessChecker(some_settings)
        program_correctness_checker.check_all()
        program_correctness_checker.collect_statistics()


def check_fixes_correctness(settings: List[Settings], transformation: Transformation):
    for some_settings in settings:
        fixes_correctness_checker: FixesCorrectnessChecker = FixesCorrectnessChecker(some_settings, transformation)
        fixes_correctness_checker.check_all()
        fixes_correctness_checker.collect_statistics()


def check_similarity(settings: List[Settings], transformation: Transformation, reference: Reference):
    for some_settings in settings:
        similarity_checker: SimilarityChecker = SimilarityChecker(some_settings, transformation, reference)
        similarity_checker.check_all()
        similarity_checker.collect_statistics()


def check(settings: List[Settings], transformation: Transformation, reference: Reference):
    check_program_correctness(settings)
    check_fixes_correctness(settings, transformation)
    check_consistency(settings, transformation)
    check_similarity(settings, transformation, reference)


def run_and_check(settings: List[Settings], transformation: Transformation, reference: Reference):
    run(settings, transformation)
    check(settings, transformation, reference)


def summary_statistics_consistency(settings: List[Settings], transformation: Transformation):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(ConsistencyChecker(some_settings, transformation))
    collect_overall_statistics(checkers)


def summary_statistics_fixes_correctness(settings: List[Settings], transformation: Transformation):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(FixesCorrectnessChecker(some_settings, transformation))
    collect_overall_statistics(checkers)


def summary_statistics_program_correctness(settings: List[Settings]):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(ProgramCorrectnessChecker(some_settings))
    collect_overall_statistics(checkers)


def merged_statistics(settings: List[Settings], transformation: Transformation, reference: Reference, minimal: bool):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(ProgramCorrectnessChecker(some_settings))
        checkers.append(FixesCorrectnessChecker(some_settings, transformation))
        checkers.append(ConsistencyChecker(some_settings, transformation))
        checkers.append(SimilarityChecker(some_settings, transformation, reference))
    overview: Overview = Overview(checkers, minimal)
    overview.collect_statistics()


def summary_statistics_similarity(settings: List[Settings], transformation: Transformation, reference: Reference):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(SimilarityChecker(some_settings, transformation, reference))
    collect_overall_statistics(checkers)


def summary_statistics(settings: List[Settings], transformation: Transformation, reference: Reference):
    summary_statistics_consistency(settings, transformation)
    summary_statistics_fixes_correctness(settings, transformation)
    summary_statistics_program_correctness(settings)
    summary_statistics_similarity(settings, transformation, reference)


def delete_results(folders: List[str], settings: Settings, extensions: List[str]):
    for folder in folders:
        settings.delete_results(folder, extensions)


def rename_results(folders: List[str], settings: Settings, new_settings: Settings):
    for folder in folders:
        settings.rename_results(folder, new_settings)


def copy_results(folders: List[str], settings: Settings, new_settings: Settings, extensions: List[str]):
    for folder in folders:
        settings.copy_results(folder, new_settings, extensions)


def delete_cached_results(settings: [Settings], extensions: List[str]):
    for some_settings in settings:
        delete_results(['cached'], some_settings, extensions)


def rename_cached_results(settings: Settings, new_settings: Settings):
    rename_results(['cached'], settings, new_settings)


def copy_cached_results(settings: Settings, new_settings: Settings, extensions: List[str]):
    copy_results(['cached'], settings, new_settings, extensions)


def delete_consistency_results(settings: List[Settings], extensions: List[str], transformation: Transformation):
    for some_settings in settings:
        delete_results(['consistent', 'inconsistent', 'unknown'], some_settings, extensions)
        consistency_checker: ConsistencyChecker = ConsistencyChecker(some_settings, transformation)
        consistency_checker.delete_all_statistics()


def rename_consistency_results(settings: Settings, extensions: [str]):
    rename_results(['consistent', 'inconsistent', 'unknown'], settings, extensions)


def delete_correctness_results(settings: List[Settings], extensions: List[str], transformation: Transformation):
    for some_settings in settings:
        delete_results(['correct', 'incorrect', 'no_program'], some_settings, extensions)
        if '.py' in extensions:
            program_correctness_checker: ProgramCorrectnessChecker = ProgramCorrectnessChecker(some_settings)
            program_correctness_checker.delete_all_statistics()
        if '.txt' in extensions:
            fixes_correctness_checker: FixesCorrectnessChecker = FixesCorrectnessChecker(some_settings, transformation)
            fixes_correctness_checker.delete_all_statistics()


def rename_correctness_results(settings: Settings, new_settings: Settings):
    rename_results(['correct', 'incorrect'], settings, new_settings)


def delete_similarity_results(settings: List[Settings], transformation: Transformation, reference: Reference):
    for some_settings in settings:
        similarity_checker: SimilarityChecker = SimilarityChecker(some_settings, transformation, reference)
        similarity_checker.delete_results()
        similarity_checker.delete_all_statistics()


def delete_all_results(settings: List[Settings], extensions: List[str], trans: Transformation, reference: Reference):
    delete_cached_results(settings, extensions)
    delete_consistency_results(settings, extensions, trans)
    delete_correctness_results(settings, extensions, trans)
    delete_similarity_results(settings, trans, reference)


def main():
    insert_print: Transformation = InsertPrint()
    generator: VariantGenerator = VariantGenerator([insert_print])
    # generate(generator)

    base_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False, check_fixed_program=False,
                                 percentage_for_validation=0, check_fixes=False, max_attempts=1)

    program_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False,
                                    check_fixed_program=True, percentage_for_validation=0.5,
                                    check_fixes=False, max_attempts=5)

    fixes_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False,
                                  check_fixed_program=False, percentage_for_validation=0,
                                  check_fixes=True, max_attempts=5)

    program_fixes_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False,
                                          check_fixed_program=True, percentage_for_validation=0.5,
                                          check_fixes=True, max_attempts=5)

    program_fixes_incremental_35: Settings = Settings(model='gpt-3.5-turbo',
                                                      incremental_prompting=True,
                                                      check_fixed_program=True,
                                                      percentage_for_validation=0.5,
                                                      check_fixes=True, max_attempts=5)

    base_4: Settings = Settings(model='gpt-4', incremental_prompting=False, check_fixed_program=False,
                                percentage_for_validation=0, check_fixes=False, max_attempts=1)

    program_4: Settings = Settings(model='gpt-4', incremental_prompting=False,
                                   check_fixed_program=True, percentage_for_validation=0.5,
                                   check_fixes=False, max_attempts=5)

    fixes_4: Settings = Settings(model='gpt-4', incremental_prompting=False,
                                 check_fixed_program=False, percentage_for_validation=0,
                                 check_fixes=True, max_attempts=5)

    program_fixes_4: Settings = Settings(model='gpt-4', incremental_prompting=False,
                                         check_fixed_program=True, percentage_for_validation=0.5,
                                         check_fixes=True, max_attempts=5)

    program_fixes_incremental_4: Settings = Settings(model='gpt-4', incremental_prompting=True,
                                                     check_fixed_program=True, percentage_for_validation=0.5,
                                                     check_fixes=True, max_attempts=5)

    all_settings_35: [Settings] = [base_35, program_35, fixes_35, program_fixes_35, program_fixes_incremental_35]
    all_settings_4: [Settings] = [base_4, program_4, fixes_4, program_fixes_4, program_fixes_incremental_4]

    human_solution: Reference = Reference.MANUALLY_WRITTEN_SOLUTION
    buggy_program: Reference = Reference.BUGGY_PROGRAM

    # run_and_check([base_35], insert_print, human_solution)
    # copy_cached_results(base_35, fixes_35, ['.py'])
    # delete_cached_results([program_fixes_35], ['.txt'])
    # check_similarity(all_settings_35 + all_settings_4, insert_print, buggy_program)
    # check([base_35], insert_print, buggy_program)
    # check([fixes_35], insert_print, buggy_program)
    # delete_correctness_results([program_fixes_35], ['.py', '.txt'], insert_print)
    # copy_cached_results(program_35, program_fixes_35, ['.py'])
    # delete_cached_results([program_fixes_35], ['.txt'])
    # run_and_check([fixes_35], insert_print, buggy_program)
    # run_and_check([program_fixes_35], insert_print, buggy_program)

    # run_and_check([base_4], insert_print, buggy_program)
    # run_and_check([program_4], insert_print, buggy_program)
    # copy_cached_results(base_4, fixes_4, ['.py'])
    # run_and_check([fixes_4], transformation)
    # copy_cached_results(program_4, program_fixes_4, ['.py'])
    # delete_correctness_results([program_fixes_4], ['.py', '.txt'], insert_print)
    # run_and_check([program_fixes_4], insert_print, buggy_program)

    # delete_correctness_results(all_settings_35 + all_settings_4, ['.py', '.txt'], insert_print)
    # delete_consistency_results(all_settings_35 + all_settings_4, ['.py', '.txt'], insert_print)
    # delete_similarity_results(all_settings_35 + all_settings_4, insert_print, buggy_program)
    # check_fixes_correctness(all_settings_35 + all_settings_4, insert_print)
    # check_program_correctness(all_settings_35 + all_settings_4)
    # check_consistency(all_settings_35 + all_settings_4, insert_print)
    # check_similarity(all_settings_35 + all_settings_4, insert_print, buggy_program)

    # check_similarity(all_settings_35, insert_print, buggy_program)
    # delete_correctness_results(all_settings_35 + all_settings_4, ['.txt'], insert_print)
    # delete_consistency_results(all_settings_35 + all_settings_4, ['.py', '.txt'], insert_print)
    # delete_similarity_results(all_settings_35 + all_settings_4, insert_print, buggy_program)
    # check(all_settings_35 + all_settings_4, insert_print, buggy_program)

    # summary_statistics(all_settings_35, insert_print, buggy_program)
    # summary_statistics(all_settings_4, insert_print, buggy_program)

    # merged_statistics(all_settings_35, insert_print, buggy_program, minimal=False)
    # merged_statistics(all_settings_4, insert_print, buggy_program, minimal=False)

    # merged_statistics(all_settings_35, insert_print, buggy_program, minimal=True)
    # merged_statistics(all_settings_4, insert_print, buggy_program, minimal=True)
    incremental: [Settings] = [program_fixes_incremental_35, program_fixes_incremental_4]
    check_similarity(incremental, insert_print, human_solution)


if __name__ == '__main__':
    main()
