import ast
import os
from ast import AST
from typing import List

from src.llm.LanguageModel import LanguageModel
from src.validator.Fix import Fix


class MockLanguageModel(LanguageModel):

    def __init__(self, model):
        super().__init__(model)

    def answer(self, problem: str, program_file: str) -> (AST, List[Fix]):
        program_path = os.path.dirname(program_file).replace('/variants', '')
        fixed_program_path = os.path.join(program_path, 'fixed.py')
        return ast.parse(open(fixed_program_path, 'r').read()), ['Line 3: moved the while statement']
