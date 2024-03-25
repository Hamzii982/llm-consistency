from copy import deepcopy
from typing import List

from src.checker.statistical_results.Constants import Consts


def unique(elements):
    seen = set()
    return [x for x in elements if not (x in seen or seen.add(x))]


def summary(statistics: List, overall: bool = False):
    summary_stats = deepcopy(statistics[0])
    summary_stats.data[Consts.PROG] = ''
    if overall:
        summary_stats.data[Consts.PROB] = Consts.OVERALL
    summary_stats.add_summary(statistics)
    return summary_stats
