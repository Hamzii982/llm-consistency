from src.llm.InvalidFixError import InvalidFixError
from src.utils.GrammarUtils import check_grammar


class Fix:
    def __init__(self, lineno: int, text: str):
        self.lineno = lineno
        matches, hint = check_grammar(text)
        if not matches:
            raise InvalidFixError(hint)
        self.text = text

    def __str__(self):
        return 'Line ' + str(self.lineno) + ': ' + self.text

    def __eq__(self, other):
        if isinstance(other, Fix):
            if self.lineno != other.lineno:
                return False
            return self.text.replace('\"', '') == other.text.replace('\"', '')
        return False

    def __hash__(self):
        return self.lineno.__hash__() + self.text.__hash__()
