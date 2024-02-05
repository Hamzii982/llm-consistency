from math import floor

from src.utils.RunnerUtils import copy_results_for_settings, rename_results_for_settings


class Settings:

    def __init__(self, model: str, independent_queries=False, incremental_prompting=False, check_fixed_program=False,
                 percentage_for_validation=0.0, check_fixes=False, max_attempts=1, random_seed=42):
        self.llm_model: str = model
        self.independent_queries: bool = independent_queries
        self.incremental_prompting: bool = incremental_prompting
        self.check_fixed_program = check_fixed_program
        if self.check_fixed_program:
            # the percentage of test cases that should be used for validation (i.e., are given to the LLM if the
            # correctness validation of the fixed program fails (the rest are used for the final evaluation)
            assert(percentage_for_validation > 0.0)
            self.percentage_for_validation: float = percentage_for_validation
        else:
            self.percentage_for_validation = 0.0
        self.check_fixes: bool = check_fixes
        if self.independent_queries or self.check_fixed_program or self.check_fixes or self.incremental_prompting:
            assert (max_attempts >= 1)
            self.max_attempts: int = max_attempts
        else:
            self.max_attempts: int = 1
        self.random_seed = random_seed  # used for deterministically sampling the testcases

    def __str__(self):
        as_string = self.llm_model + '_'
        if self.independent_queries:
            as_string += 't'
        else:
            as_string += 'f'
        if self.incremental_prompting:
            as_string += 't'
        else:
            as_string += 'f'
        if self.check_fixed_program:
            as_string += 't'
        else:
            as_string += 'f'
        as_string += str(floor(self.percentage_for_validation * 100))
        if self.check_fixes:
            as_string += 't'
        else:
            as_string += 'f'
        as_string += str(self.max_attempts)
        return as_string

    def copy_cached_results(self, new_settings: 'Settings', extension: str):
        copy_results_for_settings('cached', self, new_settings, extension)

    def rename_cached_results(self, new_settings: 'Settings'):
        rename_results_for_settings('cached', self, new_settings)