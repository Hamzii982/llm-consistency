import openai

from src.generator.VariantGenerator import VariantGenerator
from src.generator.transformations.InsertPrint import InsertPrint
from src.llm.LanguageModel import LanguageModel
from src.llm.MockLanguageModel import MockLanguageModel
from src.validator.ConsistencyValidator import ConsistencyValidator

openai.api_key_path = 'api_key'


def main():
    #generator: VariantGenerator = VariantGenerator([InsertPrint()])
    #generator.delete_all()
    #generator.generate_all()

    validator: ConsistencyValidator = ConsistencyValidator(LanguageModel('gpt-3.5-turbo'), InsertPrint(), max_variants=5)
    #validator.validate_all()
    validator.collect_statistics()


if __name__ == '__main__':
    main()
