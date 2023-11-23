import openai

from src.generator.VariantGenerator import VariantGenerator
from src.generator.transformations.InsertPrint import InsertPrint
from src.llm.LanguageModel import LanguageModel
from src.llm.MockLanguageModel import MockLanguageModel
from src.validator.ConsistencyValidator import ConsistencyValidator
from src.validator.CorrectnessValidator import CorrectnessValidator
from src.validator.SimilarityValidator import SimilarityValidator

openai.api_key_path = 'api_key'


def main():
    #generator: VariantGenerator = VariantGenerator([InsertPrint()])
    #generator.delete_all()
    #generator.generate_all()

    llm: LanguageModel = LanguageModel('gpt-3.5-turbo')
    consistency_validator: ConsistencyValidator = ConsistencyValidator(llm, InsertPrint(), max_variants=5)
    consistency_validator.delete_results()
    #consistency_validator.validate_all()
    #consistency_validator.collect_statistics()
    correctness_validator: CorrectnessValidator = CorrectnessValidator(llm)
    correctness_validator.delete_results()
    #correctness_validator.validate_all()
    #correctness_validator.collect_statistics()
    similarity_validator: SimilarityValidator = SimilarityValidator(llm)
    #similarity_validator.validate_all()
    #similarity_validator.collect_statistics()


if __name__ == '__main__':
    main()
