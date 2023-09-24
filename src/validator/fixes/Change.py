from src.validator.fixes.FixType import FixType


class Change(FixType):

    def __init__(self, expr1: str, expr2: str):
        self.expr1 = expr1
        self.keyword = 'into'
        self.expr2 = expr2
