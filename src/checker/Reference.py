from enum import Enum


class Reference(Enum):
    BUGGY_PROGRAM = 'buggy_program'
    MANUALLY_WRITTEN_SOLUTION = 'manually_written_solution'
    LLM_FIXED_PROGRAM = 'llm_fixed_program'
    TEST_CASES = 'test_cases'

    def __str__(self):
        return str(self.value)
