class ProgramLine:

    def __init__(self, lineno: int, content: str):
        self.lineno: int = lineno
        self.content: str = content
        self.removed: bool = False

    def __str__(self):
        return self.content
