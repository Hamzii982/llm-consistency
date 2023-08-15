import openai

from src.generator.PromptGenerator import PromptGenerator
from src.validator.Validator import Validator

openai.api_key_path = 'api_key'


def main():
    validator = Validator('gpt-3.5-turbo')
    validator.validate_all()


if __name__ == '__main__':
    main()
