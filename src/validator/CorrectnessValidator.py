from src.llm.LanguageModel import LanguageModel
from src.validator.Validator import Validator


class CorrectnessValidator(Validator):

    def __init__(self, llm: LanguageModel):
        super().__init__(llm)

    def type(self) -> str:
        return 'correctness'