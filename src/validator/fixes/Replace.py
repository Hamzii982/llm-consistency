from src.validator.fixes.FixType import FixType


class Replace(FixType):

    def __init__(self, stmt1: str, stmt2: str):
        self.stmt1 = stmt1
        self.keyword = 'with'
        self.stmt2 = stmt2
