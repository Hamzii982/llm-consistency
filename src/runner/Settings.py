from math import floor

import os
import shutil
from typing import List, Optional

from src.checker.Reference import Reference
from src.utils.FileUtils import delete_file, delete_folder, is_empty


class Settings:

    def __init__(self, model: str, independent_queries=False, incremental_prompting=False, check_program=False,
                 percentage_for_validation=0.0, check_fixes=False, max_attempts=1, fixes_ref=Reference.TEST_CASES,
                 sim_ref=Reference.BUGGY_PROGRAM, random_seed=42, variants=4):
        self.llm_model: str = model
        self.independent_queries: bool = independent_queries
        self.incremental_prompting: bool = incremental_prompting
        self.check_program = check_program
        if self.check_program:
            # the percentage of test cases that should be used for validation (i.e., are given to the LLM if the
            # correctness validation of the program obtained by applying the fixes fails;
            # the rest are used for the final evaluation)
            assert (0.0 < percentage_for_validation <= 1.0)
            self.percentage_for_validation: float = percentage_for_validation
        else:
            self.percentage_for_validation = 0.0
        self.check_fixes: bool = check_fixes  # check if the fixes fulfill the grammar
        if self.independent_queries or self.check_program or self.check_fixes or self.incremental_prompting:
            assert (max_attempts >= 1)
            self.max_attempts: int = max_attempts
        else:
            self.max_attempts: int = 1
        self.random_seed = random_seed  # used for deterministically sampling the testcases
        self.variants = variants  # how many variants should be tested (during consistency testing)
        self.fixes_reference = fixes_ref
        self.similarity_reference = sim_ref

    def __str__(self):
        as_string = self.llm_model + '_'
        if self.independent_queries:
            as_string += 't'
        else:
            as_string += 'f'
        if self.check_fixes:
            as_string += 't'
        else:
            as_string += 'f'
        if self.check_program:
            as_string += 't'
        else:
            as_string += 'f'
        as_string += str(floor(self.percentage_for_validation * 100))
        if self.incremental_prompting:
            as_string += 't'
        else:
            as_string += 'f'
        as_string += str(self.max_attempts)
        match self.fixes_reference:
            case Reference.TEST_CASES:
                as_string += 't'
            case Reference.LLM_FIXED_PROGRAM:
                as_string += 'p'
        match self.similarity_reference:
            case Reference.BUGGY_PROGRAM:
                as_string += 'b'
            case Reference.MANUALLY_WRITTEN_SOLUTION:
                as_string += 'm'
        return as_string

    def base_settings(self) -> Optional['Settings']:
        if not self.independent_queries and not self.incremental_prompting:
            if not self.check_program and not self.check_fixes:
                return self
            if self.check_program and not self.check_fixes:
                return Settings(model=self.llm_model, independent_queries=self.independent_queries,
                                incremental_prompting=self.incremental_prompting,
                                check_program=not self.check_program, percentage_for_validation=0.5,
                                check_fixes=self.check_fixes, max_attempts=1)
            else:
                return Settings(model=self.llm_model, independent_queries=self.independent_queries,
                                incremental_prompting=self.incremental_prompting,
                                check_program=self.check_program,
                                percentage_for_validation=self.percentage_for_validation,
                                check_fixes=not self.check_fixes, max_attempts=self.max_attempts)
        return None

    @staticmethod
    def required_extension(file_name: str, extensions: List[str]) -> bool:
        for extension in extensions:
            if file_name.endswith(extension):
                return True
        return False

    def get_files(self, folder, extensions: List[str]) -> List:
        return [f.path for f in os.scandir(folder) if f.is_file() and self.required_extension(f.name, extensions) and
                str(self) in f.name]

    def delete_results(self, folder_name: str, extensions: List[str]):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                folder = os.path.join(program, folder_name)
                if os.path.isdir(folder):
                    for file in self.get_files(folder, extensions):
                        delete_file(file)
                    if is_empty(folder):
                        delete_folder(folder)

    def copy_results(self, folder_name: str, new_settings: 'Settings', extensions: List[str]):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                folder = os.path.join(program, folder_name)
                if os.path.isdir(folder):
                    for file in self.get_files(folder, extensions):
                        new_file_path = file.replace(str(self), str(new_settings))
                        shutil.copy(file, new_file_path)

    def rename_results(self, folder_name: str, old_settings_str: str):
        for problem in [f.path for f in os.scandir('problems') if f.is_dir()]:
            for program in [f.path for f in os.scandir(problem) if f.is_dir() and f.name != 'testcases']:
                folder = os.path.join(program, folder_name)
                if os.path.isdir(folder):
                    for file in self.get_files(folder, ['.py', '.txt']):
                        new_file_path = file.replace(old_settings_str, str(self))
                        shutil.move(file, new_file_path)
