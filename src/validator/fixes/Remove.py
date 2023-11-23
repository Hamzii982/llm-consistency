from src.validator.fixes.FixType import FixType


class Remove(FixType):

    def __init__(self, stmt: str):
        self.stmt = stmt