from enum import Enum


class CorrectnessStatus(Enum):
    CORRECT = 'correct'
    INCORRECT = 'incorrect'

    def __str__(self):
        return str(self.value)
