from copy import deepcopy
from typing import List

from src.checker.statistical_results.Constants import Consts
from src.checker.statistical_results.MergedStatistics import MergedStatistics
from src.checker.statistical_results.Statistics import Statistics


def unique(elements):
    seen = set()
    return [x for x in elements if not (x in seen or seen.add(x))]


def summary(statistics: List, overall: bool = False):
    summary_stats: Statistics = deepcopy(statistics[0])
    summary_stats.add_summary(statistics)
    summary_stats.data[Consts.PROG] = ''
    if overall:
        summary_stats.data[Consts.PROB] = Consts.OVERALL
    summary_stats.already_computed_summary = True
    print(summary_stats.data)
    return summary_stats


def merge(stats: Statistics, other_stats: Statistics) -> MergedStatistics:
    assert stats.data[Consts.SETTINGS] == other_stats.data[Consts.SETTINGS]
    assert stats.data[Consts.PROB] == other_stats.data[Consts.PROB]
    assert stats.data[Consts.PROG] == other_stats.data[Consts.PROG]
    result = MergedStatistics(stats.data[Consts.SETTINGS], stats.data[Consts.PROB], stats.data[Consts.PROG],
                              stats, other_stats)
    result.data = stats.data.copy()
    result.data.update(other_stats.data)
    result.mandatory_keys = unique(stats.mandatory_keys + other_stats.mandatory_keys)
    result.summary_keys = unique(stats.summary_keys + other_stats.summary_keys)
    return result
