from enum import Enum


class Reference(Enum):
    BUGGY_PROGRAM = 'buggy_program'
    MANUALLY_WRITTEN_SOLUTION = 'manually_written_solution'

    def __str__(self):
        return str(self.value)
