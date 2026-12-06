from __future__ import annotations

from common import *
from itertools import product

import re

COLORS = 'roygbv'

# part1
# rgbrgbrgbr -> rgb   | rgbrgbrgbr
# ?rv        -> vr    | ?|rv
# o??v???y   -> ovyvo | o|??|v|???|y
# ??bg?v??   -> bvbg  | ??|bg|?|v|??
# ??b?????   -> b     | ??|b|?????
# ???        -> r     | ???

# part2
# rro|vbr|g|o|g|ryybv|r|o
# rrovbrgogryybvro|rrovbrgogryybvrorrovbrgogryybvrorrovbrgogryybvrorrovbr
# rro???g?g?????r?|??????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
# rro|???|g|?|g|?????|r|???????

# Thought process
# 1. Break the target into segments that are either fixed characters or wildcards
# 2. For fixed segments, try c, then cc, then ccc up to the segment length


class Segment:
    def __init__(self, text: str):
        self.text = text

    def next_pattern(self):
        limit = len(self.text)
        if self.text.startswith('?'):
            length = 1
            while length <= limit:
                # Generate all base-6 numbers of this length
                for i in range(6 ** length):
                    # Convert i to base-6 representation
                    digits = []
                    num = i
                    for _ in range(length):
                        digits.append(COLORS[num % 6])
                        num //= 6
                    yield ''.join(reversed(digits))
                length += 1
        else:
            for i in range(1, limit+1):
                yield self.text[:i]


class Segments:
    def __init__(self, text: str, runner=None):
        self.runner = runner
        self.segments = []

        chunk = ''
        fixed = True
        for c in text:
            if fixed:
                if c == '?':
                    if chunk:
                        self.segments.append(Segment(chunk))
                    fixed = False
                    chunk = ''
                chunk += c
            else:
                if c in COLORS:
                    if chunk:
                        self.segments.append(Segment(chunk))
                    fixed = True
                    chunk = ''
                chunk += c
        if chunk:
            self.segments.append(Segment(chunk))

    def __len__(self):
        return len(self.segments)

    def generators(self, s: int):
        generators = []
        for segment in self.segments[:s]:
            generators.append(segment.next_pattern())
        return generators

    def patterns(self):
        for s in range(1, len(self.segments)+1):
            gens = list(reversed(self.generators(s)))
            for pattern in product(*gens):
                yield ''.join(reversed(pattern))


class Day04(Puzzle):
    """Solution for day 04 (Perilous Pier)"""

    def parse_data(self, filename: str) -> Data:
        return self.read_stripped(filename)

    @cache
    def get_regex(self, line: str) -> re.Pattern:
        return re.compile(line.replace('?', '.'))

    def check_instruction(self, line: str, instruction: str) -> bool:
        length = len(line)
        repeat = length // len(instruction) + 1
        expanded = (instruction*repeat)[:length]

        try:
            matched = self.get_regex(line).fullmatch(expanded)
            return matched is not None

        except re.error as e:
            print('Regex error occurred')
            print(f'ins: {instruction}')
            print(f'exp: {expanded}')
            print(f'tgt: {line}')
            print(e)
            return False

    def lom2(self, target: str) -> tuple[int, int]:
        segment = Segment('?'*len(target))
        patterns = segment.next_pattern()
        for i, pattern in enumerate(patterns, 1):
            if self.check_instruction(target, pattern):
                return len(pattern), i

        return -1, 1

    def lom3(self, target: str) -> tuple[int, int]:
        segments = Segments(target)
        patterns = segments.patterns()
        for i, pattern in enumerate(patterns, 1):
            if self.check_instruction(target, pattern):
                return len(pattern), i

        return -1, 1

    def part1(self, data: Data) -> PuzzleResult:
        results = [self.lom2(x) for x in data]
        result: int = sum(r[0] for r in results)
        counts: int = sum(r[1] for r in results)
        print(f'{self.runner.instant_}: Counts: {counts}')
        return result

    def part2(self, data: Data) -> PuzzleResult:
        data_no_nl: str = ''.join(data)
        result, counts = self.lom3(data_no_nl)
        print(f'{self.runner.instant_}: Counts: {counts}')
        return result


runner = Runner(Day04, 'real.data', 'test1.data', 'test2.data')
# runner.run([16, None], [None, 16])
# runner.run([16, None], [None, 16], testonly=True)
# runner.run([16, None], testonly=True)
runner.run([16, None])
