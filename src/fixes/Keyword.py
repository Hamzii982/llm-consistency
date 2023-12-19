from enum import Enum


class Keyword(Enum):
    AFTER = 'after'
    BEFORE = 'before'
    INSIDE = 'inside'
    OUTSIDE = 'outside'
    WITH = 'with'

    def __str__(self):
        return str(self.value)
