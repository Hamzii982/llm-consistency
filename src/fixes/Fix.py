from abc import ABC
from typing import Optional

from src.fixes.executable.Program import Program


class Fix(ABC):
    def __init__(self, lineno: int, text: str):
        self.lineno: int = lineno
        self.text: str = text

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

    def apply_to_program(self, buggy_program: Program, fixed_program: Optional[Program] = None):
        pass
