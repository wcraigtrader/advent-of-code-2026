from __future__ import annotations

import os
import sys
import time

from puzzle import Data, PuzzleResult

from math import isnan, nan
from typing import Any, Optional

IGNORE: float = nan


class Runner:

    def __init__(self, clazz, datafile: str = 'real.data', *testfiles: str) -> None:
        self.puzzle = clazz()

        self.base: str = os.path.dirname(sys.argv[0])
        self.datafile: str = datafile
        self.testfiles: tuple[str, ...] = testfiles or ('test.data',)

        self.data: Data = None
        self.tests: list[Data] = []

        self._started = 0
        self._elapsed = 0
        self._overall = 0

    def __repr__(self) -> str:
        text: str = self.puzzle.__class__.__name__.replace('Day', 'Day ')
        return f'{text}: {self.puzzle.__doc__}' if self.puzzle.__doc__ else text

# ----- Test runner -------------------------------------------------------

    @staticmethod
    def _data_length(data: Any) -> int:
        return 1 if not hasattr(data, '__len__') else len(data)

    def create_data(self, type: str, filename: str) -> Data:
        data: Data = self.puzzle.parse_data(filename)
        if not isinstance(data, list) and not isinstance(data, str):
            setattr(data, 'datatype', type)
        return data

    def run(self,
            test1: Optional[PuzzleResult] = None,
            test2: Optional[PuzzleResult] = None,
            **keywords) -> None:
        """Load data and run tests"""

        print(f'===== {self} =====')

        self.testonly: bool = keywords.get('testonly', False)

        try:
            if self.check_data_files():
                return

            self.start()
            self.tests: list[Data] = [self.create_data('test', tf) for tf in self.testfiles]
            self.stop()
            print(f'{self.elapsed_}: parsed test data {[self._data_length(t) for t in self.tests]}')

            if not self.testonly:
                self.start()
                self.data = self.create_data('real', self.datafile)
                self.stop()
                print(f'{self.elapsed_}: parsed real data [{self._data_length(self.data)}]')

            skip: bool = keywords.get('skip', False)

            if test1 is not None and not skip:
                try:
                    if isinstance(test1, dict):
                        self.map_test('part1', **test1)
                    elif isinstance(test1, list):
                        if len(self.tests) == len(test1):
                            self.multi_test('part1', test1, self.tests, True)
                        else:
                            self.multi_test(
                                'part1', test1, self.tests[0], False)
                    else:
                        self.single_test('part1', test1)
                except AssertionError as e:
                    print(f'part 1 failed: {" ".join(e.args)}')

            if test2 is not None:
                try:
                    if isinstance(test2, dict):
                        self.map_test('part2', **test2)
                    elif isinstance(test2, list):
                        if len(self.tests) == len(test2):
                            self.multi_test('part2', test2, self.tests, True)
                        else:
                            self.multi_test(
                                'part2', test2, self.tests[0], False)
                    else:
                        self.single_test('part2', test2)
                except AssertionError as e:
                    print(f'part 2 failed: {" ".join(e.args)}')

            print(f'{self.overall_}: total')

        except NotImplementedError as e:
            print(f'{self.__class__.__name__}: {" ".join(e.args)} not implemented.')

    def check_data_files(self):
        filenames = [self.datafile]
        filenames.extend(self.testfiles)

        errors = False
        for filename in filenames:
            pathname = os.path.relpath(os.path.join(self.base, filename))
            try:
                stat = os.stat(pathname)
                if stat.st_size == 0:
                    print(f'Data file {pathname} is empty.')
                    errors = True

            except FileNotFoundError:
                print(f'Data file {pathname} is missing.')
                errors = True

        return errors

    def single_test(self, name: str, expected, test_index: int = 0) -> None:
        """Execute one test run and one real run for part1 or part2"""

        method = getattr(self.puzzle, name)

        if expected is not None and not isnan(expected):
            self.start()
            self.puzzle.currentfile = self.testfiles[test_index]
            test_result = method(self.tests[test_index])
            self.stop()
            print(f'{self.elapsed_}: {name} test = {test_result}')
            assert test_result == expected, f'Was {test_result}, should have been {expected}'

        if not self.testonly:
            self.start()
            self.puzzle.currentfile = self.datafile
            real_result = method(self.data)
            self.stop()
            print(f'{self.elapsed_}: {name} real = {real_result}')

    def multi_test(self, name: str, expectations: list, testdata: list, multifile: bool) -> None:
        """Execute multiple test runs and one real run for part1 or part2"""

        method = getattr(self.puzzle, name)

        for i, (test, expected) in enumerate(zip(testdata, expectations), 1):
            if expected is not None and not isnan(expected):
                self.start()
                self.puzzle.currentfile = self.testfiles[i-1]
                result = method(test)
                self.stop()
                passed = 'passed' if result == expected else 'failed'
                print(
                    f'{self.elapsed_}: {name} test {i}, {expected} == {result} => {passed}')

        if not self.testonly:
            self.start()
            self.puzzle.currentfile = self.datafile
            real_result: PuzzleResult = method(self.data) if multifile else method(self.data[0])
            self.stop()
            print(f'{self.elapsed_}: {name} real = {real_result}')

    def map_test(self, name: str, **keywords: dict) -> None:
        """Execute one test run and one real run for part1 or part2"""

        method = getattr(self.puzzle, name)
        expected: Optional[Any] = keywords.get('expected')

        self.start()
        self.puzzle.currentfile = self.testfiles[0]
        test_result = method(self.tests[0], keywords.get('test', None))
        self.stop()
        print(f'{self.elapsed_}: {name} test = {test_result}')

        if not isnan(expected):  # type: ignore
            assert test_result == expected, f'Was {test_result}, should have been {expected}'

        if not self.testonly:
            self.start()
            self.puzzle.currentfile = self.datafile
            real_result = method(self.data, keywords.get('real', None))
            self.stop()
            print(f'{self.elapsed_}: {name} real = {real_result}')

    # ----- Internal methods --------------------------------------------------

    def start(self) -> None:
        """Start a timer"""
        self._started: int = time.perf_counter_ns()

    def stop(self) -> None:
        """Stop the timer and save the elapsed time in milliseconds"""
        self._elapsed: float = (time.perf_counter_ns() - self._started) / 1_000_000
        self._overall += self._elapsed

    @property
    def elapsed_(self) -> str:
        """Format the elapsed time in milliseconds"""
        return f'{self._elapsed:10,.3f} ms'

    @property
    def overall_(self) -> str:
        """Format the overall time in milliseconds"""
        return f'{self._overall:10,.3f} ms'

    @property
    def instant_(self) -> str:
        instant: float = (time.perf_counter_ns() - self._started) / 1_000_000
        return f'{instant:10,.3f} ms'


__all__: list[str] = ["Runner", "IGNORE"]
