class ProgramLine:

    def __init__(self, lineno: int, content: str):
        self.lineno: int = lineno
        self.content: str = content
        self.removed: bool = False
        self.test_driver: bool = False
        self.additional_statement: bool = False

    def __str__(self):
        return self.content

    def is_empty(self) -> bool:
        return len(self.content) == 0

    def __eq__(self, other):
        if isinstance(other, ProgramLine):
            if self.lineno != other.lineno:
                return False
            return self.content == other.content
        return False
