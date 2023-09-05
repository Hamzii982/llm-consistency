class Fix:
    def __init__(self, lineno: int, text: str):
        self.lineno = lineno
        self.text = text

    def __str__(self):
        return 'Line ' + str(self.lineno) + ': ' + self.text

    def __eq__(self, other):
        if isinstance(other, Fix):
            return self.lineno == other.lineno and self.text == other.text
        return False

    def __hash__(self):
        return self.lineno.__hash__() + self.text.__hash__()
