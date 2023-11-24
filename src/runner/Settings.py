from src.llm.LanguageModel import LanguageModel


class Settings:

    def __init__(self, model: str, incremental_prompting=False, check_fixes=True, max_attempts: int = 5):
        self.llm_model: str = model
        self.incremental_prompting: bool = incremental_prompting
        self.check_fixes: bool = check_fixes
        if self.check_fixes:
            self.max_attempts: int = max_attempts
        else:
            self.max_attempts: int = 0
        self.llm: LanguageModel = LanguageModel(self.llm_model, self.incremental_prompting,
                                                self.check_fixes, self.max_attempts)

    def __str__(self):
        as_string = self.llm_model + '_'
        if self.incremental_prompting:
            as_string += 't'
        else:
            as_string += 'f'
        if self.check_fixes:
            as_string += 't'
        else:
            as_string += 'f'
        as_string += str(self.max_attempts)
        return as_string
