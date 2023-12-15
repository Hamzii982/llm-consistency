import openai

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

    settings: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False, check_fixed_program=False,
                                  percentage_for_validation=0, check_fixes=True, max_attempts=1)

    runner: ExperimentsRunner = ExperimentsRunner(settings)
    #runner.delete_cached_results('.txt')
    #runner.run_all()

    transformation: Transformation = InsertPrint()
    consistency_checker: ConsistencyChecker = ConsistencyChecker(settings, transformation)
    #consistency_checker.delete_results(['.txt'])
    #consistency_checker.check_all()
    #consistency_checker.collect_statistics()

    correctness_checker: ProgramCorrectnessChecker = ProgramCorrectnessChecker(settings)
    #correctness_checker.delete_results(['.txt', '.py'])
    #correctness_checker.check_all()
    #correctness_checker.collect_statistics()

    similarity_checker: SimilarityChecker = SimilarityChecker(settings, transformation)
    #similarity_checker.delete_results([])
    #similarity_checker.check_all()
    #similarity_checker.collect_statistics()


if __name__ == '__main__':
    main()
