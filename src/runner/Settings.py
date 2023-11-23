from src.llm.LanguageModel import LanguageModel


class Settings:

    def __init__(self, model: str, incremental_prompting=False, check_fixes=True, max_grammar_attempts: int = 5):
        self.llm = LanguageModel(model, incremental_prompting, check_fixes, max_grammar_attempts)
        self.check_fixes = check_fixes
        self.incremental_prompting = incremental_prompting

    def __str__(self):
        as_string = self.llm.model + '_'
        if self.llm.incremental_prompting:
            as_string += 't'
        else:
            as_string += 'f'
        if self.llm.check_fixes:
            as_string += 't'
        else:
            as_string += 'f'
        as_string += str(self.llm.max_grammar_attempts)
        return as_string
