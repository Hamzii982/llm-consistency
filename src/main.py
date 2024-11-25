import os
from typing import List

import openai

from src.checker.Checker import Checker
from src.checker.FixesCorrectnessChecker import FixesCorrectnessChecker
from src.checker.Reference import Reference
from src.checker.statistics.Overview import Overview
from src.generator.BenchmarkGenerator import BenchmarkGenerator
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


def run(settings: List[Settings], trans: Transformation, refs: List[Reference]):
    for ref in refs:
        for some_settings in settings:
            runner: ExperimentsRunner = ExperimentsRunner(some_settings, trans, ref)
            runner.run_all()


def check_consistency(settings: List[Settings], trans: Transformation):
    for some_settings in settings:
        c_checker: ConsistencyChecker = ConsistencyChecker(some_settings, trans)
        c_checker.check_all()
        c_checker.collect_statistics()


def check_program_correctness(settings: List[Settings]):
    for some_settings in settings:
        pc_checker: ProgramCorrectnessChecker = ProgramCorrectnessChecker(some_settings)
        pc_checker.check_all()
        pc_checker.collect_statistics()


def check_fixes_correctness(settings: List[Settings], trans: Transformation, refs: List[Reference]):
    for ref in refs:
        for some_settings in settings:
            fc_checker: FixesCorrectnessChecker = FixesCorrectnessChecker(some_settings, trans, ref)
            fc_checker.check_all()
            fc_checker.collect_statistics()


def check_similarity(settings: List[Settings], trans: Transformation, refs: List[Reference]):
    for ref in refs:
        for some_settings in settings:
            s_checker: SimilarityChecker = SimilarityChecker(some_settings, trans, ref)
            s_checker.check_all()
            s_checker.collect_statistics()


def check(settings: List[Settings], trans: Transformation, fixes_refs: List[Reference], sim_refs: List[Reference]):
    check_program_correctness(settings)
    check_fixes_correctness(settings, trans, fixes_refs)
    check_consistency(settings, trans)
    check_similarity(settings, trans, sim_refs)


def run_and_check(settings: List[Settings], trans: Transformation, fixes_refs: List[Reference],
                  sim_refs: List[Reference]):
    run(settings, trans, fixes_refs)
    check(settings, trans, fixes_refs, sim_refs)


def summary_statistics_consistency(settings: List[Settings], trans: Transformation):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(ConsistencyChecker(some_settings, trans))
    collect_overall_statistics(checkers)


def summary_statistics_fixes_correctness(settings: List[Settings], trans: Transformation, ref: Reference):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(FixesCorrectnessChecker(some_settings, trans, ref))
    collect_overall_statistics(checkers)


def summary_statistics_program_correctness(settings: List[Settings]):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(ProgramCorrectnessChecker(some_settings))
    collect_overall_statistics(checkers)


def create_overview(settings: List[Settings], trans: Transformation, fixes_ref: Reference, sim_ref: Reference,
                    minimal: bool) -> Overview:
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(ProgramCorrectnessChecker(some_settings))
        checkers.append(FixesCorrectnessChecker(some_settings, trans, fixes_ref))
        checkers.append(ConsistencyChecker(some_settings, trans))
        checkers.append(SimilarityChecker(some_settings, trans, sim_ref))
    overview: Overview = Overview(checkers, minimal, fixes_ref)
    return overview


def merged_statistics(settings: List[Settings], trans: Transformation, fixes_refs: List[Reference], sim_ref: Reference,
                      minimal: bool):
    for fixes_ref in fixes_refs:
        overview = create_overview(settings, trans, fixes_ref, sim_ref, minimal)
        overview.collect_statistics()


def delete_merged_statistics(settings: List[Settings], trans: Transformation, fixes_refs: List[Reference],
                             sim_refs: List[Reference], minimal: bool):
    for fixes_ref in fixes_refs:
        for sim_ref in sim_refs:
            overview = create_overview(settings, trans, fixes_ref, sim_ref, minimal)
            overview.delete_statistics()


def summary_statistics_similarity(settings: List[Settings], trans: Transformation, ref: Reference):
    checkers: List[Checker] = []
    for some_settings in settings:
        checkers.append(SimilarityChecker(some_settings, trans, ref))
    collect_overall_statistics(checkers)


def summary_statistics(settings: List[Settings], trans: Transformation, fixes_refs: List[Reference],
                       sim_ref: Reference):
    for fixes_ref in fixes_refs:
        summary_statistics_consistency(settings, trans)
        summary_statistics_fixes_correctness(settings, trans, fixes_ref)
        summary_statistics_program_correctness(settings)
        summary_statistics_similarity(settings, trans, sim_ref)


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


def delete_consistency_results(settings: List[Settings], extensions: List[str], trans: Transformation):
    for some_settings in settings:
        consistency_checker: ConsistencyChecker = ConsistencyChecker(some_settings, trans)
        consistency_checker.delete_all_statistics()
        delete_results(['consistent', 'inconsistent', 'unknown'], some_settings, extensions)


def rename_consistency_results(settings: Settings, extensions: [str]):
    rename_results(['consistent', 'inconsistent', 'unknown'], settings, extensions)


def delete_correctness_results(settings: List[Settings], extensions: List[str], trans: Transformation, ref: Reference):
    for some_settings in settings:
        if '.py' in extensions:
            program_correctness_checker: ProgramCorrectnessChecker = ProgramCorrectnessChecker(some_settings)
            program_correctness_checker.delete_all_statistics()
        if '.txt' in extensions:
            fixes_correctness_checker: FixesCorrectnessChecker = FixesCorrectnessChecker(some_settings, trans, ref)
            fixes_correctness_checker.delete_all_statistics()
        delete_results([os.path.join('correct', str(ref)),
                        os.path.join('incorrect', str(ref)),
                        os.path.join('no_program', str(ref))], some_settings, extensions)


def rename_correctness_results(settings: Settings, new_settings: Settings):
    rename_results(['correct', 'incorrect'], settings, new_settings)


def delete_similarity_results(settings: List[Settings], trans: Transformation, ref: Reference):
    for some_settings in settings:
        similarity_checker: SimilarityChecker = SimilarityChecker(some_settings, trans, ref)
        similarity_checker.delete_results()
        similarity_checker.delete_all_statistics()


def delete_all_results(settings: List[Settings], extensions: List[str], trans: Transformation,
                       fixes_refs: List[Reference], sim_refs: List[Reference]):
    delete_cached_results(settings, extensions)
    delete_consistency_results(settings, extensions, trans)
    for fixes_ref in fixes_refs:
        delete_correctness_results(settings, extensions, trans, fixes_ref)
    for sim_ref in sim_refs:
        delete_similarity_results(settings, trans, sim_ref)


def main():
    benchmark_generator = BenchmarkGenerator(10)
    benchmark_generator.select()

    insert_print: Transformation = InsertPrint()
    generator: VariantGenerator = VariantGenerator([insert_print])
    generator.generate_all()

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

    all_settings_35: List[Settings] = [base_35, program_35, fixes_35, program_fixes_35, program_fixes_incremental_35]
    all_settings_4: List[Settings] = [base_4, program_4, fixes_4, program_fixes_4, program_fixes_incremental_4]

    human_solution: Reference = Reference.MANUALLY_WRITTEN_SOLUTION
    buggy_program: Reference = Reference.BUGGY_PROGRAM
    llm_fixed_program: Reference = Reference.LLM_FIXED_PROGRAM
    test_cases: Reference = Reference.TEST_CASES

    delete_all_results(all_settings_35 + all_settings_4, ['.py', '.txt', ], insert_print,
                       [llm_fixed_program, test_cases], [buggy_program, human_solution])
    delete_merged_statistics(all_settings_35, insert_print, [llm_fixed_program, test_cases],
                             [buggy_program, human_solution], minimal=True)
    delete_merged_statistics(all_settings_35, insert_print, [llm_fixed_program, test_cases],
                             [buggy_program, human_solution], minimal=False)
    delete_merged_statistics(all_settings_4, insert_print, [llm_fixed_program, test_cases],
                             [buggy_program, human_solution], minimal=True)
    delete_merged_statistics(all_settings_4, insert_print, [llm_fixed_program, test_cases],
                             [buggy_program, human_solution], minimal=False)

    run_and_check(all_settings_35 + all_settings_4, insert_print, [llm_fixed_program, test_cases], [buggy_program])

    summary_statistics(all_settings_35, insert_print, [llm_fixed_program, test_cases], buggy_program)
    summary_statistics(all_settings_4, insert_print, [llm_fixed_program, test_cases], buggy_program)

    merged_statistics(all_settings_35, insert_print, [llm_fixed_program, test_cases], buggy_program, minimal=False)
    merged_statistics(all_settings_4, insert_print, [llm_fixed_program, test_cases], buggy_program, minimal=False)

    merged_statistics(all_settings_35, insert_print, [llm_fixed_program, test_cases], buggy_program, minimal=True)
    merged_statistics(all_settings_4, insert_print, [llm_fixed_program, test_cases], buggy_program, minimal=True)

    incremental: [Settings] = [program_fixes_incremental_35, program_fixes_incremental_4]
    check_similarity(incremental, insert_print, [human_solution])


if __name__ == '__main__':
    main()
