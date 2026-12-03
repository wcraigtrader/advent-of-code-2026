from __future__ import annotations
from typing import Any

from common import *
from collections import Counter
from functools import reduce


class Day01(Puzzle):
    """Solution for day 01 (Dusty Shed)"""

    def parse_data(self, filename: str) -> list[tuple[int, int]]:
        # Count the occurrences of each integer in the input file
        # Return a sorted list of (integer, count) tuples by count in descending order
        counts: Counter[Any] = Counter(self.read_factory_list(filename, factory=int))
        return counts.most_common()

    def part1(self, data: Data) -> PuzzleResult:
        result: int = reduce(lambda x, y: x * y, (t[0] for t in data[:3]), 1)
        return result

    def part2(self, data: Data) -> PuzzleResult:
        result: int = reduce(lambda x, y: x * y, (t[0] for t in data[-3:]), 1)
        return result


runner = Runner(Day01)
runner.run(186276, 193050)
