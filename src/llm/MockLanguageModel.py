import os
from typing import List

from src.llm.LanguageModel import LanguageModel
from src.validator.fixes.Fix import Fix


class MockLanguageModel(LanguageModel):

    def __init__(self, model):
        super().__init__(model, False, True, 5)
        self.cached_fixes = None

    def answer_fixed_program(self, problem: str, program_file: str) -> (str, List):
        program_path = os.path.dirname(program_file).replace('/variants', '')
        cached_program, self.cached_fixes = self.get_cached_results(program_path)
        if cached_program is not None:
            return cached_program, []
        fixed_program_path = os.path.join(program_path, 'fixed.py')
        return open(fixed_program_path, 'r').read(), []

    def answer_fixes(self, conversation: List, solution_class: str, counter: int = 0) -> List[Fix]:
        if self.cached_fixes is not None:
            return self.cached_fixes
        return [Fix(3, 'move while (i > 5) to line 6', self.check_fixes),
                Fix(7, 'replace ab = Solution() with ab = Solution', self.check_fixes),
                Fix(16, 'replace "print(ob.merge(S1, S2))" with "print(ob.merge(S1, S2))', self.check_fixes),
                Fix(34, 'replace "return v + S2[-w:]" with "return v + S1[-w:]"', self.check_fixes)]
