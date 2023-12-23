from enum import Enum


class Keyword(Enum):
    BECAUSE = 'because'
    INTO = 'into'
    WITH = 'with'

    def __str__(self):
        return str(self.value)
