from __future__ import annotations

from common import *
from collections import Counter


WAYPOINTS: str = 'roygbv'


class Day02(Puzzle):
    """Solution for day 02 (Fulminating Farmland)"""

    @property
    def origin(self) -> str:
        return WAYPOINTS[0]

    @property
    def waypoints(self) -> str:
        return WAYPOINTS + WAYPOINTS

    @cache
    def distance(self, here, there) -> int:
        offset: int = self.waypoints.index(here)
        distance: int = self.waypoints.index(there, offset+1) - offset
        return distance

    @cache
    def farthest(self, waypoint) -> list[str]:
        pos: int = self.waypoints.index(waypoint)
        farthest = list(reversed(self.waypoints[pos+1:pos+len(WAYPOINTS)]))
        return farthest

    def travelled(self, program: str) -> int:
        travelled: int = 0
        current: str = self.origin
        for waypoint in program:
            travelled += self.distance(current, waypoint)
            current = waypoint
        return travelled

    def rearrange(self, program: str) -> str:
        counts: Counter[str] = Counter(program)
        longest: str = ''
        current: str = self.origin
        while len(counts):
            longest += current * counts[current]
            del counts[current]
            for next_farthest in self.farthest(current):
                if next_farthest in counts:
                    current = next_farthest
                    break
        return longest

    def parse_data(self, filename: str) -> Data:
        return self.read_blob(filename).strip()

    def part1(self, data: str) -> PuzzleResult:
        return self.travelled(data)

    def part2(self, data: str) -> PuzzleResult:
        return self.travelled(self.rearrange(data))


runner = Runner(Day02, 'real.data',
                'test1.data', 'test2.data', 'test3.data', 'test4.data',
                'test5.data', 'test6.data', 'test7.data', 'test8.data')
runner.run(
    [16, 11, 30, 35, None, None, None, None],
    [None, None, None, None, 32, 33, 55, 103]
)
