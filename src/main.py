import openai

from src.generator.VariantGenerator import VariantGenerator
from src.generator.transformations.InsertPrint import InsertPrint
from src.runner.ExperimentsRunner import ExperimentsRunner
from src.runner.Settings import Settings
from src.validator.ConsistencyValidator import ConsistencyValidator
from src.validator.CorrectnessValidator import CorrectnessValidator
from src.validator.SimilarityValidator import SimilarityValidator

openai.api_key_path = 'api_key'


def main():
    generator: VariantGenerator = VariantGenerator([InsertPrint()])
    #generator.delete_all()
    #generator.generate_all()

    settings: Settings = Settings(model='gpt-3.5-turbo', incremental_prompting=False, check_fixed_program=False,
                                  percentage_for_validation=0.0, check_fixes=False, max_attempts=1)

    runner: ExperimentsRunner = ExperimentsRunner(settings)
    #runner.run_all()

    consistency_validator: ConsistencyValidator = ConsistencyValidator(settings, InsertPrint())
    #consistency_validator.delete_results()
    #consistency_validator.validate_all()
    consistency_validator.collect_statistics()

    correctness_validator: CorrectnessValidator = CorrectnessValidator(settings)
    #correctness_validator.delete_results()
    #correctness_validator.validate_all()
    correctness_validator.collect_statistics()

    similarity_validator: SimilarityValidator = SimilarityValidator(settings)
    #similarity_validator.validate_all()
    similarity_validator.collect_statistics()


if __name__ == '__main__':
    main()
