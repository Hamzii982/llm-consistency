from enum import Enum


class Consts(Enum):
    ATTEMPTS = 'Max attempts'
    AVERAGE_VARIANTS = 'Average edit distance (variants)'
    CHECK_FIXES = 'Check fixes'
    CHECK_PROG = 'Check fixed program'
    CONSISTENT_FIXES = 'Consistent fixes'
    CONSISTENT_FIXES_PERCENT = 'Consistent fixes [%]'
    CONSISTENT_PROG = 'Consistent program (with/without trans)'
    CONSISTENT_PROG_PERCENT = 'Consistent program [%]'
    CONSISTENT_PROG_TRANS = 'Consistent program (with trans)'
    CONSISTENT_PROG_NO_TRANS = 'Consistent program (removed trans)'
    DISTANCE_PROG = 'Edit distance fixed program'
    INC = 'Incremental prompting'
    INCONSISTENT_FIXES = 'Inconsistent fixes'
    INCONSISTENT_PROG = 'Inconsistent program'
    INVALID_FIXES = 'Invalid fixes'
    IND = 'Independent queries'
    LLM = 'LLM'
    MAX_VARIANTS = 'Max edit distance (variants)'
    MIN_VARIANTS = 'Min edit distance (variants)'
    NOT_APPLICABLE = 'Not applicable trans'
    OVERALL = 'Overall'
    PROB = 'Problem'
    PROG = 'Program'
    SETTINGS = 'Settings'
    TESTCASES = 'Testcases'
    TESTCASES_PERCENT = 'Percentage of testcases for validation'
    TESTED_PROGS = 'Tested fixed programs (program + variants)'
    VARIANTS = 'Tested variants'

    def __str__(self):
        return str(self.value)
