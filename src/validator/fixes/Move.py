from src.validator.fixes.FixType import FixType


class Move(FixType):

    def __init__(self, stmt1: str, keyword: str, stmt2: str):
        self.stmt1 = stmt1
        self.keyword = keyword
        self.stmt2 = stmt2
