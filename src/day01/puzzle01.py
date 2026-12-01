from __future__ import annotations

from common import *
from collections import Counter
from functools import reduce


class Day01(Puzzle):
    """Solution for day 01"""

    def parse_data(self, filename: str) -> list[tuple[str, int]]:
        counts = Counter(self.read_stripped(filename))
        return counts.most_common()

    def part1(self, data: Data) -> PuzzleResult:
        tops = data[:3]
        result = reduce(lambda x, y: x * y, (int(t[0]) for t in tops), 1)
        return result

    def part2(self, data: Data) -> PuzzleResult:
        bottoms = data[-3:]
        result = reduce(lambda x, y: x * y, (int(t[0]) for t in bottoms), 1)
        return result


puzzle = Day01()
puzzle.run(186276, 193050)
