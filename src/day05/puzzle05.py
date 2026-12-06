from __future__ import annotations

from common import *

from enum import Enum
from itertools import product


Operation = Enum('Operation', ['DIGIT', 'MULTIPLY', 'DIVIDE', 'REPLACE', 'OCT', 'BKSP'])


@dataclass(frozen=True)
class Button:
    text: str
    op: Operation
    val1: int | None = None
    val2: int | None = None

    def press(self, display: int) -> int:
        if self.op == Operation.DIGIT:
            return display * 10 + (self.val1 or 0)
        elif self.op == Operation.MULTIPLY:
            return display * (self.val1 or 1)
        elif self.op == Operation.DIVIDE:
            return display // (self.val1 or 1)
        elif self.op == Operation.REPLACE:
            return int(str(display).replace(str(self.val1), str(self.val2)))
        elif self.op == Operation.OCT:
            return int(oct(display)[2:])
        elif self.op == Operation.BKSP:
            return int(str(display)[:-1] or '0')
        else:
            raise ValueError(f"Unknown operation: {self.op}")

    def __repr__(self) -> str:
        return self.text

    @classmethod
    def parse(cls, line: str):
        groups = line.split(' ')
        buttons: list[Button] = []
        for text in groups:
            label: str = text.replace('[', '').replace(']', '')
            if label.startswith('*'):
                buttons.append(cls(text, Operation.MULTIPLY, int(label[1:])))
            elif label.startswith('/'):
                buttons.append(cls(text, Operation.DIVIDE, int(label[1:])))
            elif '->' in label:
                v1, _, v2 = label.partition('->')
                buttons.append(cls(text, Operation.REPLACE, int(v1), int(v2)))
            elif label == 'oct':
                buttons.append(cls(text, Operation.OCT))
            elif label == 'bksp':
                buttons.append(cls(text, Operation.BKSP))
            elif label.isdigit():
                buttons.append(cls(text, Operation.DIGIT, int(label)))
            else:
                raise ValueError(f"Unknown button label: {text}")
        return buttons


class FancyMicrowave:

    def __init__(self, lines):
        self.buttons = Button.parse(lines[0])

    def press_up_to_3(self) -> int:
        results = set()
        for i in range(0, 4):
            for sequence in product(self.buttons, repeat=i):
                display = 0
                for button in sequence:
                    display = button.press(display)
                results.add(display)
        return sum(set(results))

    def press_infinite(self) -> int:
        results: set[int] = set([0])

        def press(pair: tuple[Button, int]) -> int:
            button, display = pair
            return button.press(display)

        def valid(display: int) -> bool:
            return display < 10_000 and display not in results

        changes = True
        while changes:
            additions = set(filter(valid, map(press, product(self.buttons, results))))
            if additions:
                results.update(additions)
            else:
                changes = False

        return sum(results)


class Day05(Puzzle):
    """Solution for day 05 (Rhythmic Factory)"""

    def parse_data(self, filename: str) -> Data:
        return FancyMicrowave(self.read_stripped(filename))

    def part1(self, data: FancyMicrowave) -> PuzzleResult:
        return data.press_up_to_3()

    def part2(self, data: FancyMicrowave) -> PuzzleResult:
        return data.press_infinite()


runner = Runner(Day05)
runner.run(4268, 35332647)
