import re
from copy import deepcopy
from typing import List

from src.checker.statistics.Constants import Consts
from src.checker.statistics.Statistics import Statistics


def unique(elements: List):
    seen = set()
    return [x for x in elements if not (x in seen or seen.add(x))]


def get_number(file_path: str) -> int:
    matched = re.search(r'\d+', re.search(r'prog_\d+', file_path).group(0))
    return int(matched.group(0))


def sorted_programs(programs: List) -> List:
    return sorted(programs, key=lambda prog: get_number(prog))


def summary(statistics: List[Statistics], overall: bool = False):
    summary_stats: Statistics = deepcopy(statistics[0])
    summary_stats.add_summary(statistics)
    summary_stats.data[Consts.PROG] = ''
    if overall:
        summary_stats.data[Consts.PROB] = Consts.OVERALL
    summary_stats.already_computed_summary = True
    return summary_stats


def merge(stats: Statistics, other_stats: Statistics) -> Statistics:
    assert stats.data[Consts.SETTINGS] == other_stats.data[Consts.SETTINGS]
    assert stats.data[Consts.PROB] == other_stats.data[Consts.PROB]
    assert stats.data[Consts.PROG] == other_stats.data[Consts.PROG]
    result = Statistics(stats.data[Consts.SETTINGS], stats.data[Consts.PROB], stats.data[Consts.PROG])
    result.types = result.types.union(stats.types, other_stats.types)
    result.data = stats.data.copy()
    result.data.update(other_stats.data)
    result.mandatory_keys = unique(stats.mandatory_keys + other_stats.mandatory_keys)
    result.not_show = unique(stats.not_show + other_stats.not_show)
    result.sum_keys = unique(stats.sum_keys + other_stats.sum_keys)
    result.mean_keys = unique(stats.mean_keys + other_stats.mean_keys)
    return result
