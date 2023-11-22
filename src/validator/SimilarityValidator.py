import os

from src.llm.LanguageModel import LanguageModel
from src.utils.ValidatorUtils import get_fixed_program_path
from src.validator.Validator import Validator
from src.validator.statistics.SimilarityStatistics import SimilarityStatistics


class SimilarityValidator(Validator):

    def __init__(self, llm: LanguageModel):
        super().__init__(llm)

    def type(self) -> str:
        return 'similarity'

    def statistics_for_program(self, problem_path, program_path) -> SimilarityStatistics:
        stats = SimilarityStatistics(self.llm.model, os.path.basename(problem_path), os.path.basename(program_path))
        stats.tested_programs = len([get_fixed_program_path(program_path, self.llm.model)])
        return stats

    def summary(self, statistics: [SimilarityStatistics]) -> SimilarityStatistics:
        summary_stats = SimilarityStatistics(statistics[0].model, statistics[0].problem)
        summary_stats.tested_programs = sum([s.tested_programs for s in statistics])
        for s in statistics:
            summary_stats.edit_distances += s.edit_distances
        return summary_stats
