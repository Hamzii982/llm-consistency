from enum import Enum


class CorrectnessStatus(Enum):
    CORRECT = 'correct'
    INCORRECT = 'incorrect'
    NO_PROGRAM = 'no_program'

    def __str__(self):
        return str(self.value)
