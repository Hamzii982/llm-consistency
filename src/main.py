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


def main():
    generator: VariantGenerator = VariantGenerator([InsertPrint()])
    #generator.delete_all()
    #generator.generate_all()

    settings: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=True, check_fixed_program=False,
                                  percentage_for_validation=0, check_fixes=False, max_attempts=5)

    runner: ExperimentsRunner = ExperimentsRunner(settings)
    #runner.delete_cached_results(['.txt', '.py'])
    #runner.run_all()

    transformation: Transformation = InsertPrint()
    consistency_checker: ConsistencyChecker = ConsistencyChecker(settings, transformation)
    #consistency_checker.delete_results(['.txt'])
    #consistency_checker.check_all()
    #consistency_checker.collect_statistics()

    program_correctness_checker: ProgramCorrectnessChecker = ProgramCorrectnessChecker(settings)
    #program_correctness_checker.delete_results(['.py'])
    #program_correctness_checker.check_all()
    #program_correctness_checker.collect_statistics()

    fixes_correctness_checker: FixesCorrectnessChecker = FixesCorrectnessChecker(settings, transformation)
    fixes_correctness_checker.delete_results(['.txt'])
    #fixes_correctness_checker.check_all()
    #fixes_correctness_checker.collect_statistics()

    similarity_checker: SimilarityChecker = SimilarityChecker(settings, transformation)
    #similarity_checker.delete_results([])
    #similarity_checker.check_all()
    #similarity_checker.collect_statistics()


if __name__ == '__main__':
    main()
