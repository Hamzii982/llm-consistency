class InvalidFixError(Exception):

    def __init__(self, hint: str = ''):
        self.hint = hint
