from __future__ import annotations

from common import *
from typing import Any


class TreeMap(Grid):

    def __init__(self, lines):
        # Use a sparse grid, using 1 for trees
        super().__init__(lines, sparse=True, conversion=self.conversion, default=0)

    def check_all_orthogonal_squares(self) -> int:
        count: int = 0
        for pos in self.keys():
            dc: int = self.max_col - GridCol(pos)
            dr: int = self.max_row - GridRow(pos)
            maximum: int = min(dc, dr)
            for distance in range(1, maximum+1):
                if self.check_orthogonal_square(pos, distance):
                    count += 1
        return count

    def check_orthogonal_square(self, ul: GridPosition, distance) -> bool:
        ur: GridPosition = ul + RIGHT * distance
        ll: GridPosition = ul + DOWN * distance
        lr: GridPosition = ul + RIGHT * distance + DOWN * distance
        return self[ur] and self[ll] and self[lr]

    def check_all_rotated_squares(self) -> int:
        count: int = 0
        farthest: GridPosition = GridPosition(self.max_row, self.max_col)
        for pos in self.keys():
            maximum: int = GridOrthogonalDistance(pos, farthest)
            for dc in range(1, min(maximum+1, self.max_col - GridCol(pos) + 1)):
                for dr in range(0, min(maximum-dc+1, self.max_row - GridRow(pos) + 1)):
                    if self.check_rotated_square(pos, dc, dr):
                        count += 1
        return count

    def check_rotated_square(self, ul: GridPosition, dc: int, dr: int) -> bool:
        ur: GridPosition = ul + RIGHT * dc + DOWN * dr
        ll: GridPosition = ul + LEFT * dr + DOWN * dc
        lr: GridPosition = ll + RIGHT * dc + DOWN * dr
        return self[ur] and self[ll] and self[lr]

    @staticmethod
    def conversion(ch: str) -> Any:
        return None if ch == '.' else 1


class Day03(Puzzle):
    """Solution for day 03 (Foggy Forest)"""

    def parse_data(self, filename: str) -> Data:
        return TreeMap(self.read_stripped(filename))

    def part1(self, data: TreeMap) -> PuzzleResult:
        return data.check_all_orthogonal_squares()

    def part2(self, data: TreeMap) -> PuzzleResult:
        return data.check_all_rotated_squares()


runner = Runner(Day03, 'real.data',
                'test01.data', 'test02.data', 'test03.data', 'test04.data',
                'test05.data', 'test06.data', 'test07.data', 'test08.data',
                'test09.data', 'test10.data',
                'test11.data', 'test12.data', 'test13.data', 'test14.data',
                'test15.data', 'test16.data', 'test17.data', 'test18.data',
                )

runner.run(
    [1, 1, 1, 1, 2, 2, 2, 2, 5, 30, None, None, None, None, None, None, None, None],
    [None, None, None, None, None, None, None, None, None, None, 1, 1, 1, 1, 6, 6, 5, 196]
)
