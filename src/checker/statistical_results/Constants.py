from enum import Enum


class Consts(Enum):
    ATTEMPTS = 'Max attempts'
    CHECK_FIXES = 'Check fixes'
    CHECK_PROG = 'Check fixed program'
    CONSISTENT_PROG = 'Consistent program (with/without trans)'
    CONSISTENT_PROG_PERCENT = 'Consistent program [%]'
    CONSISTENT_PROG_TRANS = 'Consistent program (with trans)'
    CONSISTENT_PROG_NO_TRANS = 'Consistent program (removed trans)'
    INC = 'Incremental prompting'
    IND = 'Independent queries'
    LLM = 'LLM'
    OVERALL = 'Overall'
    PROB = 'Problem'
    PROG = 'Program'
    SETTINGS = 'Settings'
    TESTCASES_PERCENT = 'Percentage of testcases for validation'
    VARIANTS = 'Tested variants'
