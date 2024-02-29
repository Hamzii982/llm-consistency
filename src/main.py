import openai

from src.checker.FixesCorrectnessChecker import FixesCorrectnessChecker
from src.generator.VariantGenerator import VariantGenerator
from src.generator.transformations.InsertPrint import InsertPrint
from src.generator.transformations.Transformation import Transformation
from src.runner.ExperimentsRunner import ExperimentsRunner
from src.runner.Settings import Settings
from src.checker.ConsistencyChecker import ConsistencyChecker
from src.checker.ProgramCorrectnessChecker import ProgramCorrectnessChecker
from src.checker.SimilarityChecker import SimilarityChecker

openai.api_key_path = 'api_key'


def generate(generator: VariantGenerator):
    generator.delete_all()
    generator.generate_all()


def run(settings: Settings, transformation: Transformation):
    runner: ExperimentsRunner = ExperimentsRunner(settings, transformation)
    runner.run_all()


def check_consistency(settings: Settings, transformation: Transformation):
    consistency_checker: ConsistencyChecker = ConsistencyChecker(settings, transformation)
    consistency_checker.check_all()
    consistency_checker.collect_statistics()


def check_program_correctness(settings: Settings):
    program_correctness_checker: ProgramCorrectnessChecker = ProgramCorrectnessChecker(settings)
    program_correctness_checker.check_all()
    program_correctness_checker.collect_statistics()


def check_fixes_correctness(settings: Settings, transformation: Transformation):
    fixes_correctness_checker: FixesCorrectnessChecker = FixesCorrectnessChecker(settings, transformation)
    fixes_correctness_checker.check_all()
    fixes_correctness_checker.collect_statistics()


def check_similarity(settings: Settings, transformation: Transformation):
    similarity_checker: SimilarityChecker = SimilarityChecker(settings, transformation)
    # similarity_checker.delete_results()
    similarity_checker.check_all()
    similarity_checker.collect_statistics()


def check(settings: Settings, transformation: Transformation):
    check_program_correctness(settings)
    check_fixes_correctness(settings, transformation)
    check_consistency(settings, transformation)
    check_similarity(settings, transformation)


def run_and_check(settings: Settings, transformation: Transformation):
    run(settings, transformation)
    check(settings, transformation)


def delete_results(folders: [str], settings: Settings, extensions: [str]):
    for folder in folders:
        settings.delete_results(folder, extensions)


def rename_results(folders: [str], settings: Settings, new_settings: Settings):
    for folder in folders:
        settings.rename_results(folder, new_settings)


def copy_results(folders: [str], settings: Settings, new_settings: Settings, extensions: [str]):
    for folder in folders:
        settings.copy_results(folder, new_settings, extensions)


def delete_cached_results(settings: Settings, extensions: [str]):
    delete_results(['cached'], settings, extensions)


def rename_cached_results(settings: Settings, extensions: [str]):
    rename_results(['cached'], settings, extensions)


def copy_cached_results(settings: Settings, new_settings: Settings, extensions: [str]):
    copy_results(['cached'], settings, new_settings, extensions)


def delete_consistency_results(settings: Settings, extensions: [str]):
    delete_results(['consistent', 'inconsistent', 'unknown'], settings, extensions)


def rename_consistency_results(settings: Settings, extensions: [str]):
    rename_results(['consistent', 'inconsistent', 'unknown'], settings, extensions)


def delete_correctness_results(settings: Settings, extensions: [str]):
    delete_results(['correct', 'incorrect'], settings, extensions)


def rename_correctness_results(settings: Settings, extensions: [str]):
    rename_results(['correct', 'incorrect'], settings, extensions)


def delete_all_results(settings: Settings, extensions: [str]):
    delete_cached_results(settings, extensions)
    delete_consistency_results(settings, extensions)
    delete_correctness_results(settings, extensions)


def main():
    transformation: Transformation = InsertPrint()
    generator: VariantGenerator = VariantGenerator([transformation])
    # generate(generator)

    base_settings_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False, check_fixed_program=False,
                                          percentage_for_validation=0, check_fixes=False, max_attempts=1)

    settings_check_program_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False,
                                                   check_fixed_program=True, percentage_for_validation=0.5,
                                                   check_fixes=False, max_attempts=5)

    settings_check_fixes_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False,
                                                 check_fixed_program=False, percentage_for_validation=0,
                                                 check_fixes=True, max_attempts=5)

    settings_check_program_and_fixes_35: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False,
                                                             check_fixed_program=True, percentage_for_validation=0.5,
                                                             check_fixes=True, max_attempts=5)

    base_settings_4: Settings = Settings(model='gpt-4', incremental_prompting=False, check_fixed_program=False,
                                         percentage_for_validation=0, check_fixes=False, max_attempts=1)

    settings_check_program_4: Settings = Settings(model='gpt-4', incremental_prompting=False,
                                                  check_fixed_program=True, percentage_for_validation=0.5,
                                                  check_fixes=False, max_attempts=5)

    settings_check_fixes_4: Settings = Settings(model='gpt-4', incremental_prompting=False,
                                                check_fixed_program=False, percentage_for_validation=0,
                                                check_fixes=True, max_attempts=5)

    settings_check_program_and_fixes_4: Settings = Settings(model='gpt-4', incremental_prompting=False,
                                                            check_fixed_program=True, percentage_for_validation=0.5,
                                                            check_fixes=True, max_attempts=5)

    # run_and_check(base_settings_35, transformation)
    # copy_cached_results(base_settings_35, settings_check_fixes_35, ['.py'])
    # delete_correctness_results(settings_check_fixes_35, ['.txt'])
    # delete_consistency_results(settings_check_fixes_35, ['.txt'])
    # delete_cached_results(settings_check_fixes_35, ['.txt'])
    # delete_correctness_results(settings_check_program_and_fixes_35, ['.txt'])
    # delete_consistency_results(settings_check_program_and_fixes_35, ['.txt'])
    # delete_cached_results(settings_check_program_and_fixes_35, ['.txt'])
    # check(base_settings_35, transformation)
    # check(settings_check_fixes_35, transformation)
    # copy_cached_results(settings_check_fixes_35, settings_check_program_and_fixes_35, ['.py'])
    run_and_check(settings_check_program_and_fixes_35, transformation)

    # run_and_check(base_settings_4, transformation)
    # check(base_settings_4, transformation)
    # run_and_check(settings_check_program_4, transformation)
    # copy_cached_results(base_settings_4, settings_check_fixes_4, ['.py'])
    # run_and_check(settings_check_fixes_4, transformation)


if __name__ == '__main__':
    main()
