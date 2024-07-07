from enum import Enum


class StatisticsType(Enum):
    FIXES_CORRECTNESS = 'fixes correctness'
    PROGRAM_CORRECTNESS = 'program correctness'
    CONSISTENCY = 'consistency'
    SIMILARITY = 'similarity'
