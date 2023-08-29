class Fix:
    def __init__(self, lineno: int, text: str):
        self.lineno = lineno
        self.text = text

    def __str__(self):
        return 'Line ' + str(self.lineno) + ': ' + self.text
