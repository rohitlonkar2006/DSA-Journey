<div align="center">

<img src="./assets/dsa-banner.svg" alt="DSA Journey" width="100%">

# Data Structures & Algorithms Journey

[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active-22C55E?style=for-the-badge)](.)
[![Focus](https://img.shields.io/badge/Focus-DSA-7C3AED?style=for-the-badge)](.)
[![License](https://img.shields.io/badge/License-Educational-F59E0B?style=for-the-badge)](.)

A structured, hands-on Python repository for mastering Data Structures and Algorithms through consistent daily practice.

</div>

## Table of Contents

- [Overview](#overview)
- [Learning Path](#learning-path)
- [Practice Workflow](#practice-workflow)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Practice Standards](#practice-standards)
- [Progress](#progress)
- [Contributing](#contributing)

## Overview

This repository documents a practical DSA learning journey using Python. Each day introduces, reinforces, or applies a computer science concept through focused examples and problem-solving exercises.

**Core topics covered**

| Area | Examples |
|:--|:--|
| Python Fundamentals | Bytecode (`dis`), memory sizing (`sys.getsizeof`), call stack inspection (`traceback`, `inspect`), modules |
| Arrays & Lists | Slicing reversal, digit-to-array conversion, frequency counting, second largest element |
| Recursion | Base cases, call stacks, nested list sum/flattening, subset generation, Tower of Hanoi |
| Pattern Printing | Nested-loop star patterns (pyramids, inverted pyramid, rhombus) |
| Strings | Character transformation, string building, defanging IPv4 addresses |
| Algorithm Analysis | Time complexity, auxiliary space complexity, optimization |

## Learning Path

<div align="center">
  <img src="./assets/learning-path.svg" alt="DSA learning progression" width="100%">
</div>

The learning sequence progresses from foundational Python internals (`Day-01`–`Day-05`) to topic-based problem sets (`1-Array` through `4-String`) so concepts can be revisited and practiced in sequence.

## Practice Workflow

<div align="center">
  <img src="./assets/practice-workflow.svg" alt="Recommended DSA practice workflow" width="100%">
</div>

1. **Understand** the problem, input, output, constraints, and edge cases.
2. **Solve independently** before comparing approaches.
3. **Analyze** the solution for correctness and complexity.
4. **Review** and re-solve later to strengthen retention.

## Repository Structure

```text
DSA-Journey/
└── Rohit/
    ├── 1-Array/
    ├── 2-Recursion/
    ├── 3-Patterns/
    ├── 4-String/
    ├── Day-01/
    ├── Day-02/
    ├── Day-03/
    ├── Day-04/
    ├── Day-05/
    ├── assets/
    │   ├── dsa-banner.svg
    │   ├── learning-path.svg
    │   └── practice-workflow.svg
    ├── src/
    │   └── rohit/
    ├── main.py
    ├── pyproject.toml
    ├── requirements.txt
    ├── test.py
    ├── uv.lock
    └── README.md
```

### Key Topics by Directory

| Directory | Focus |
|:--|:--|
| `Day-01` | Python bytecode disassembly (`dis`) and helper modules |
| `Day-02` | Python object memory sizing with `sys.getsizeof` |
| `Day-03` | Call stack and frame inspection (`traceback`, `inspect`) |
| `Day-04` | Finding the second largest element in a list |
| `Day-05` | Digit counting, linear search index, and recursive string reversal |
| `1-Array` | Array reversal, digit-to-array conversion, and frequency counting |
| `2-Recursion` | Nested list sum, list flattening, subset generation, and Tower of Hanoi |
| `3-Patterns` | Star pattern printing with nested loops |
| `4-String` | String manipulation (defanging an IPv4 address; `last-word-index.py` in progress) |

### Topic Exercises

#### `1-Array`

| Exercise | File | Concepts |
|:--|:--|:--|
| Reverse an array | [`reverse-array.py`](./1-Array/reverse-array.py) | Slicing, list indexing |
| Find the most frequent number | [`frequent_number_count.py`](./1-Array/frequent_number_count.py) | Frequency counting, array traversal |
| Convert number to array | [`num_to_arr.py`](./1-Array/num_to_arr.py) | String conversion, list building |

The frequent-number exercise uses a fixed-size count array to track how many times each mark appears. A mark in the range `0-100` can be used as an index, and the highest index among equal maximum counts is returned.

#### `2-Recursion`

| Exercise | File | Concepts |
|:--|:--|:--|
| Sum of nested lists | [`array-sum.py`](./2-Recursion/array-sum.py) | Recursive traversal, `isinstance` |
| Flatten a nested list | [`flatten-list.py`](./2-Recursion/flatten-list.py) | Accumulator parameter, space optimization |
| Generate all subsets | [`subset-of-array.py`](./2-Recursion/subset-of-array.py) | Backtracking, include/exclude recursion |
| Tower of Hanoi | [`hanoi.py`](./2-Recursion/hanoi.py) | Divide and conquer, recursive calls |
| Practice sheet | [`Tab47 - Recursion Practice Sheet.pdf`](<./2-Recursion/Tab47 - Recursion Practice Sheet.pdf>) | Reference problems |

#### `3-Patterns`

| Exercise | File | Concepts |
|:--|:--|:--|
| Half pyramid | [`pyramid.py`](./3-Patterns/pyramid.py) | Nested loops, user input |
| Inverted pyramid | [`inverted_pyramid.py`](./3-Patterns/inverted_pyramid.py) | Decrementing inner loops |
| Centered pyramid | [`middle_pyramid.py`](./3-Patterns/middle_pyramid.py) | Leading spaces, odd star counts |
| Rhombus / square grid | [`rhombus.py`](./3-Patterns/rhombus.py) | Rectangular loop grid |
| Combined pyramid pattern | [`hallow_traingle.py`](./3-Patterns/hallow_traingle.py) | Multi-loop pattern composition |

#### `4-String`

| Exercise | File | Concepts |
|:--|:--|:--|
| Defang an IP address | [`convert-ip.py`](./4-String/convert-ip.py) | List accumulation, `str.join` |
| Last word index | `last-word-index.py` | In progress |

## Getting Started

### Prerequisites

- Python 3.13 or later
- `uv` recommended for environment and package management
- Git for cloning and version control

### Installation

Clone the repository and enter the Python project:

```bash
git clone https://github.com/rohitlonkar2006/DSA-Journey.git
cd DSA-Journey/Rohit
```

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies (with `uv` or `pip`):

```bash
uv sync
# or
pip install -r requirements.txt
```

### Run a Program

```bash
python main.py
```

Run an exercise by providing its relative path:

```bash
python 1-Array/reverse-array.py
python 1-Array/frequent_number_count.py
python 2-Recursion/flatten-list.py
python 4-String/convert-ip.py
```

> On macOS or Linux, activate the environment with `source .venv/bin/activate`.

## Practice Standards

- Write clear, readable Python code.
- Prefer descriptive variable and function names.
- Separate input, processing, and output where practical.
- Test normal cases, empty inputs, and boundary conditions.
- Analyze both time and auxiliary space complexity.
- Revisit older problems periodically.

### Complexity Reference

| Complexity | Typical Meaning |
|:--|:--|
| `O(1)` | Constant-time operation |
| `O(log n)` | Logarithmic search or division |
| `O(n)` | Linear traversal |
| `O(n log n)` | Efficient divide-and-conquer sorting |
| `O(n²)` | Common nested-loop algorithm |

## Progress

| Stage | Status |
|:--|:--|
| Python fundamentals (`Day-01` – `Day-05`) | Practiced |
| Arrays (`1-Array`) | In progress |
| Recursion (`2-Recursion`) | In progress |
| Pattern printing (`3-Patterns`) | Practiced |
| Strings (`4-String`) | In progress |
| Searching and sorting | Upcoming |
| Linked lists | Upcoming |
| Trees and graphs | Upcoming |
| Dynamic programming | Upcoming |

## Contributing

Contributions that improve explanations, add tested examples, or enhance readability are welcome.

1. Fork the repository.
2. Create a focused feature branch.
3. Keep exercises consistent with the existing topic-based directory structure.
4. Test the Python file before submitting a pull request.
5. Open a pull request with a clear description of the change.

---

<div align="center">

**Keep solving. Keep reviewing. Keep improving.**

This project is intended for educational and personal learning purposes.

</div>
