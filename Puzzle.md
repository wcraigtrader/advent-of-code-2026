# Puzzle Class Methods
## Reading Method Selection Guide

| Use Case | Method | Returns |
|----------|--------|---------|
| Simple line-by-line text | `read_stripped()` | `list[str]` |
| Keep newlines | `read_lines()` | `list[str]` |
| Entire file as text | `read_blob()` | `str` |
| Split by delimiter | `read_split()` | `list[str]` |
| Custom parsing per line | `read_factory_list()` | `list` |
| Complex parsing from all lines | `read_factory()` | custom |
| Binary/byte data per line | `read_bytes()` or `read_bytearrays()` | `list[bytes/bytearray]` |
| Binary/byte data split | `read_bytes_split()` | `list[bytes]` |

## Methods to Implement

### parse_data(filename: str) -> Data

Parses a data file and returns structured data for the puzzle.

**Parameters:**
- `filename` (str): Path to the data file to parse

**Returns:** `Data` - Parsed data in any structure appropriate for the puzzle

**Example:**
```python
def parse_data(self, filename: str) -> Data:
    return self.read_stripped(filename)
```

### part1(data: Data) -> PuzzleResult

Solves part 1 of the puzzle.

**Parameters:**
- `data` (Data): The parsed puzzle data from `parse_data()`

**Returns:** `PuzzleResult` - An int, dict, or list representing the answer

**Example:**
```python
def part1(self, data: Data) -> PuzzleResult:
    result = sum(int(x) for x in data)
    return result
```

### part2(data: Data) -> PuzzleResult

Solves part 2 of the puzzle.

**Parameters:**
- `data` (Data): The parsed puzzle data from `parse_data()`

**Returns:** `PuzzleResult` - An int, dict, or list representing the answer

**Example:**
```python
def part2(self, data: Data) -> PuzzleResult:
    result = sum(int(x) ** 2 for x in data)
    return result
```

## Data File Reading Methods

All read methods work relative to the base directory (where the script is located).

### read_blob(filename: str) -> str

Reads entire file contents as a single string without modification.

**Parameters:**
- `filename` (str): File to read

**Returns:** `str` - Complete file content

**Example:**
```python
content = self.read_blob('real.data')
```

### read_lines(filename: str) -> Data

Reads file as a list of lines with newline characters preserved.

**Parameters:**
- `filename` (str): File to read

**Returns:** `list[str]` - Lines including newline characters

**Example:**
```python
lines = self.read_lines('real.data')
# Result: ['line1\n', 'line2\n', ...]
```

### read_stripped(filename: str) -> Data

Reads file as lines with leading and trailing whitespace removed from each line.

**Parameters:**
- `filename` (str): File to read

**Returns:** `list[str]` - Lines with whitespace stripped

**Example:**
```python
lines = self.read_stripped('real.data')
# Result: ['line1', 'line2', ...]
```

This is the most commonly used method for simple line-by-line input.

### read_split(filename: str, sep: str) -> Data

Reads file contents and splits on a separator.

**Parameters:**
- `filename` (str): File to read
- `sep` (str): Separator string to split on

**Returns:** `list[str]` - Split content

**Example:**
```python
# Split on double newlines (blank lines)
sections = self.read_split('real.data', '\n\n')

# Split on commas
values = self.read_split('real.data', ',')
```

### read_factory(filename: str, factory: Callable) -> Data

Reads stripped lines and passes them to a factory function that returns a single object.

**Parameters:**
- `filename` (str): File to read
- `factory` (Callable): Function or class to process the lines. Can optionally have `.factory()` or `.parse()` methods

**Returns:** `Data` - Object created by factory function

**Example:**
```python
class InputParser:
    @staticmethod
    def parse(lines):
        result = []
        for line in lines:
            parts = line.split(',')
            result.append(int(parts[0]) + int(parts[1]))
        return result

data = self.read_factory('real.data', InputParser)
```

### read_factory_list(filename: str, factory: Callable) -> Data

Reads stripped lines and applies factory function to each line, returning a list of results.

**Parameters:**
- `filename` (str): File to read
- `factory` (Callable): Function or class to apply to each line

**Returns:** `list` - Objects created by factory for each line

**Example:**
```python
# Simple conversion of each line to an integer
numbers = self.read_factory_list('real.data', int)

# Using a custom parser class
class Point:
    @staticmethod
    def parse(line):
        x, y = line.split(',')
        return Point(int(x), int(y))

points = self.read_factory_list('real.data', Point)
```

### read_factory_lines(filename: str, factory: Callable) -> Data

Reads bare lines (with newlines preserved) and passes them to a factory function.

**Parameters:**
- `filename` (str): File to read
- `factory` (Callable): Function or class to process all lines at once

**Returns:** `Data` - Object created by factory

**Note:** Unlike `read_factory()`, lines include newline characters and are not stripped.

**Example:**
```python
def parse_grid(lines):
    return [list(line.strip()) for line in lines]

grid = self.read_factory_lines('real.data', parse_grid)
```

### read_bytes(filename: str) -> Data

Reads file in binary mode, returning lines as bytes objects.

**Parameters:**
- `filename` (str): File to read

**Returns:** `list[bytes]` - File lines as bytes (newlines removed)

**Example:**
```python
byte_lines = self.read_bytes('real.data')
```

### read_bytearrays(filename: str) -> Data

Reads file in binary mode, returning lines as mutable bytearray objects.

**Parameters:**
- `filename` (str): File to read

**Returns:** `list[bytearray]` - File lines as bytearrays

**Example:**
```python
byte_arrays = self.read_bytearrays('real.data')
byte_arrays[0][0] = ord('a')  # Mutable
```

### read_bytes_split(filename: str, sep: bytes) -> Data

Reads file in binary mode and splits on a byte separator.

**Parameters:**
- `filename` (str): File to read
- `sep` (bytes): Byte separator to split on

**Returns:** `list[bytes]` - Split byte content

**Example:**
```python
# Split on null byte
sections = self.read_bytes_split('real.data', b'\x00')

# Split on newline (as bytes)
lines = self.read_bytes_split('real.data', b'\n')
```

## Complete Example

```python
from common import *

class Day01(Puzzle):
    """Solution for Advent of Code Day 1"""

    def parse_data(self, filename: str) -> Data:
        lines = self.read_stripped(filename)
        return [int(line) for line in lines]

    def part1(self, data: Data) -> PuzzleResult:
        return sum(data)

    def part2(self, data: Data) -> PuzzleResult:
        return sum(x ** 2 for x in data)

puzzle = Day01()
puzzle.run(test1=100, test2=200)
```
