from __future__ import annotations

import time


class Timer:

    _started = 0
    _elapsed = 0
    _overall = 0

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


__all__: list[str] = ['Timer']
