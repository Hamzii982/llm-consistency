from src.llm.LanguageModel import LanguageModel


class Settings:

    def __init__(self, llm: LanguageModel):
        self.llm = llm
