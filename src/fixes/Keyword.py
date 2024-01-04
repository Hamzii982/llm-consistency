from enum import Enum


class Keyword(Enum):
    BECAUSE = 'because'
    WITH = 'with'

    def __str__(self):
        return str(self.value)
