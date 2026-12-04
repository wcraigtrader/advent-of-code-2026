from __future__ import annotations

import os
import sys

from typing import Any, IO, Callable

from timer import Timer

Data = list | Any
PuzzleResult = int | dict | list


class Puzzle(Timer):
    """This is a framework for solving each day's puzzle"""

    def __init__(self, runner) -> None:
        self.runner = runner
        self.base: str = os.path.dirname(sys.argv[0])
        self.currentfile = ''

    def __repr__(self) -> str:
        text: str = self.__class__.__name__.replace('Day', 'Day ')
        return f'{text}: {self.__doc__}' if self.__doc__ else text

    # ----- Methods each Puzzle needs to implement ----------------------------

    def parse_data(self, filename: str) -> Data:
        """Parse a data file, returning data for each part of the puzzle"""
        raise NotImplementedError('parse_data')

    def part1(self, data: Data) -> PuzzleResult:
        """Implement part 1 of the puzzle"""
        raise NotImplementedError('part1')

    def part2(self, data: Data) -> PuzzleResult:
        """Implement part 2 of the puzzle"""
        raise NotImplementedError('part2')

    # ----- Useful methods for parsing data files -----------------------------

    def read_blob(self, filename: str) -> str:
        """Read a data file, returning its entire contents as a string"""

        with self._open(filename) as df:
            return df.read()

    def read_lines(self, filename: str) -> Data:
        """Read a data file, returning a list, one entry per line"""

        with self._open(filename) as df:
            return df.readlines()

    def read_stripped(self, filename: str) -> Data:
        """Read a data file as lines, stripping leading and trailing white space"""

        return list(map(str.strip, self.read_lines(filename)))

    def read_split(self, filename: str, sep: str) -> Data:
        """Read a data file, splitting on a seperator"""

        return self.read_blob(filename).strip().split(sep)

    def read_factory(self, filename: str, factory: Callable) -> Data:
        """Read a data file as stripped lines, returning a single object created by the factory"""
        method: Callable = self._get_factory_method(factory)
        return method(self.read_stripped(filename))

    def read_factory_list(self, filename: str, factory: Callable) -> Data:
        """Read a data file as stripped lines, returning a list of objects created by factory"""
        method: Callable = self._get_factory_method(factory)
        return list(map(method, self.read_stripped(filename)))

    def read_factory_lines(self, filename: str, factory: Callable) -> Data:
        """Read a data file as bare lines, returning a single object created by the factory"""
        method: Callable = self._get_factory_method(factory)
        return method(self.read_lines(filename))

    def read_bytes(self, filename: str) -> Data:
        with self._open(filename, 'rb') as df:
            return df.read().splitlines()

    def read_bytearrays(self, filename: str) -> Data:
        return [bytearray(row) for row in self.read_bytes(filename)]

    def read_bytes_split(self, filename: str, sep: bytes) -> Data:
        with self._open(filename, 'rb') as df:
            return df.read().strip().split(sep)

    def _open(self, filename: str, mode: str = 'r') -> IO:
        return open(os.path.join(self.base, filename), mode)

    def data_path(self, filename: str, extension: str) -> str:
        name: str = filename.replace('.data', extension)
        path: str = os.path.join(self.base, name)
        return path

    def current_path(self, extension: str = '.out') -> str:
        return self.data_path(self.currentfile, extension)

    @staticmethod
    def _get_factory_method(factory: Callable) -> Callable:
        if hasattr(factory, 'factory'):
            return factory.factory
        elif hasattr(factory, 'parse'):
            return factory.parse
        else:
            return factory


__all__: list[str] = ["Data", "Puzzle", "PuzzleResult"]
