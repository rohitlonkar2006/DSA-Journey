<div align="center">

<img src="./assets/dsa-banner.svg" alt="DSA Journey 3D Animated Banner" width="100%">

<br/>

# Data Structures &amp; Algorithms Journey

[![Python](https://img.shields.io/badge/Python-3.13%2B-0EA5E9?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active-10B981?style=for-the-badge)](.)
[![Modules](https://img.shields.io/badge/Modules-10%20Active-8B5CF6?style=for-the-badge)](#complete-module-catalog)
[![Scripts](https://img.shields.io/badge/Scripts-25%20Python%20Files-EC4899?style=for-the-badge)](#repository-structure)
[![Focus](https://img.shields.io/badge/Focus-DSA%20%26%20Internals-F59E0B?style=for-the-badge)](#overview)
[![License](https://img.shields.io/badge/License-Educational-334155?style=for-the-badge)](.)

<p>
  <strong>A visual, 3D-inspired, hands-on Python lab for mastering Data Structures, Algorithms, and runtime internals — one deliberate problem at a time.</strong>
</p>

<p>
  <a href="#overview">Overview</a> •
  <a href="#3d-learning-roadmap">Roadmap</a> •
  <a href="#live-3d-algorithm-lab">3D Algorithm Lab</a> •
  <a href="#complete-module-catalog">Module Catalog</a> •
  <a href="#big-o-complexity-observatory">Complexity</a> •
  <a href="#getting-started">Getting Started</a> •
  <a href="#progress-tracker">Progress</a>
</p>

<br/>

<img src="./assets/stats-hud.svg" alt="3D Floating Telemetry Stats HUD" width="100%">

</div>

<img src="./assets/section-divider.svg" alt="" width="100%">

## Overview

This repository chronicles a structured, from-first-principles **DSA Journey in Python 3.13+**. Rather than jumping straight into black-box library calls, the progression starts under the hood — inspecting **CPython bytecode**, **object memory footprints**, and **live call-stack frames** — before scaling into **Arrays, Recursion, Pattern Loops, Strings, and Singly Linked Lists**.

> Every visual diagram in this README is a **100% self-contained animated 3D isometric SVG** (zero JavaScript, zero external image servers) stored inside [`./assets/`](./assets/) — built to animate smoothly in GitHub, modern browsers, and VS Code Markdown Preview.

### What Makes This Repository Unique

| Pillar | What You'll Find Here |
|:--|:--|
| **Internals First** | `Day-01` through `Day-05` inspect `dis` bytecode, `sys.getsizeof` memory layouts, and `inspect.currentframe()` stack frames before tackling classic DSA structures. |
| **Evolution Over Perfection** | Earlier prototypes remain commented right beside cleaner refactors (e.g., naive list concatenation vs. accumulator in [`flatten-list.py`](./2-Recursion/flatten-list.py), and nested-list nodes vs. `class Node` in [`implementation.py`](./5-Linked-List/implementation.py)). |
| **Visual 3D Intuition** | Animated isometric SVGs bring pointer chains, recursive disc movements, call stacks, and asymptotic growth curves to life. |
| **Consistent Structure** | Every module isolates one core CS mental model so exercises can be run, benchmarked, and revisited independently. |

### Core Topics at a Glance

| Domain | Concepts &amp; Python Techniques |
|:--|:--|
| **Python Internals** | Bytecode disassembly (`dis.dis`), object memory profiling (`sys.getsizeof`), call-stack traversal (`inspect`, `traceback`) |
| **Arrays &amp; Lists** | Slicing reversal, fixed-size frequency tables (`0–100`), digit extraction, single-pass runner-up tracking |
| **Recursion &amp; Backtracking** | Base cases, recursive digit counting, nested list aggregation, accumulator optimization, include/exclude power sets, Tower of Hanoi |
| **Nested-Loop Patterns** | Row/column bounds, leading-space centering, odd star widths, multi-loop composition |
| **Strings &amp; Encoding** | IPv4 defanging (`str.join`), run-length encoding (RLE compression), modulo-26 Caesar shift |
| **Linked Lists** | `Node(value, name)` pointer chaining, head-to-`None` traversal, length calculation, linear search by value or label |

<img src="./assets/section-divider.svg" alt="" width="100%">

## 3D Learning Roadmap

<div align="center">
  <img src="./assets/learning-path.svg" alt="3D Isometric Learning Path Roadmap" width="100%">
</div>

The curriculum is organized into two connected decks:

- **Tier 01 — Foundations (`Day-01`–`Day-05`)**: Understand how Python executes code, allocates memory, and tracks recursive stack frames.
- **Tier 02 — Core DSA Modules (`1-Array`–`5-Linked-List`)**: Apply those mechanics to progressively richer linear, hierarchical, and pointer-based problems.

```mermaid
flowchart LR
    subgraph T1["Tier 01 · Python Internals"]
        direction LR
        D1["Day-01<br/>Bytecode (dis)"] --> D2["Day-02<br/>Memory (getsizeof)"]
        D2 --> D3["Day-03<br/>Call Stack (inspect)"]
        D3 --> D4["Day-04<br/>Second Largest"]
        D4 --> D5["Day-05<br/>Digits · Search · Rec"]
    end

    subgraph T2["Tier 02 · Core DSA Topics"]
        direction LR
        M1["1-Array<br/>3 scripts"] --> M2["2-Recursion<br/>4 scripts + PDF"]
        M2 --> M3["3-Patterns<br/>5 scripts"]
        M3 --> M4["4-String<br/>3 + 1 WIP"]
        M4 --> M5["5-Linked-List<br/>Node + 4 ops"]
    end

    subgraph T3["Tier 03 · Upcoming"]
        direction LR
        U1["Searching & Sorting"] --> U2["Stacks & Queues"]
        U2 --> U3["Trees & Graphs"]
        U3 --> U4["Dynamic Programming"]
    end

    D5 ==> M1
    M5 -.-> U1
```

<img src="./assets/section-divider.svg" alt="" width="100%">

## 3D Engineering Practice Loop

<div align="center">
  <img src="./assets/practice-workflow.svg" alt="3D Animated Practice Workflow Loop" width="100%">
</div>

| Stage | Goal | Key Question | Deliverable |
|:--|:--|:--|:--|
| **01 · Understand** | Clarify input types, constraints, and edge cases | *What happens on empty input, duplicates, or extremes?* | Clear problem breakdown |
| **02 · Solve** | Implement independently before peeking | *Does the simplest correct logic handle every case?* | Clean working script |
| **03 · Analyze** | Measure asymptotic time &amp; auxiliary space | *Is a nested loop or extra copy avoidable?* | Big-O + memory notes |
| **04 · Review** | Refactor and revisit on a spaced schedule | *Can I write this cleanly from memory in 10 minutes?* | Retained pattern |

<img src="./assets/section-divider.svg" alt="" width="100%">

## Live 3D Algorithm Lab

### 1. Singly Linked List (`5-Linked-List/implementation.py`)

<div align="center">
  <img src="./assets/linked-list-3d.svg" alt="Live 3D Singly Linked List Animation" width="100%">
</div>

The latest module models a singly linked list in two stages: first a commented prototype using nested Python lists (`[10, [20, [30, None]]]`), then a clean `Node(value, name)` class wired as `a(10) → b(20) → c(30) → d(40) → None`.

| Function | Behavior | Time | Aux Space | Example Output |
|:--|:--|:-:|:-:|---|
| `print_list(head)` | Collects node values and joins with `--->` | `O(n)` | `O(n)` | `10--->20--->30--->40--->None` |
| `find_list(head, item)` | Compares values as strings and returns index | `O(n)` | `O(1)` | `Found at index 1` / `Not Exists` |
| `list_len(head)` | Counts nodes while advancing `current = current.next` | `O(n)` | `O(1)` | `4` |
| `get_value(head, node)` | Looks up a node by its `.name` attribute | `O(n)` | `O(1)` | `The Value At Node:b Is:20` |

### 2. Tower of Hanoi &amp; Call Stack (`2-Recursion/hanoi.py` + `Day-03/main.py`)

<div align="center">
  <img src="./assets/recursion-hanoi-3d.svg" alt="3D Tower of Hanoi and Call Stack Animation" width="100%">
</div>

- **Left — Tower of Hanoi (`n = 2`)**: Executes the exact minimal $2^n - 1 = 3$ move sequence (`A ⟶ B`, `A ⟶ C`, `B ⟶ C`) with non-overlapping parabolic arcs, mirroring `hanoi(2, "A", "B", "C")`.
- **Right — Call Stack Inspection**: Mirrors `Day-03/main.py`, which walks active execution frames via `inspect.currentframe()` and `frame.f_back` to reveal every local variable in LIFO order (`calculate_tax` → `create_invoice` → `handle_purchase` → `<module>`).

<details>
<summary><strong>Click to expand: Verified Sample Outputs &amp; Mini Walkthroughs</strong></summary>

<br/>

**Tower of Hanoi dry-run (`n = 2`, pegs `"A"`, `"B"`, `"C"`):**
```text
Moved 1 from A ---> B
Moved 2 from A ---> C
Moved 1 from B ---> C
```

**Optimization Case Study — [`2-Recursion/flatten-list.py`](./2-Recursion/flatten-list.py):**
```python
# Earlier approach (commented in file): creates a new list on every '+' concat
output = output + flatten_list(item)

# Refactored approach (active in file): mutates one shared accumulator in place
def flatten_list(data, output):
    for item in data:
        if isinstance(item, list):
            flatten_list(item, output)
        else:
            output.append(item)
    return output
# Input:  [1, [2, [3, [4, 5]]], 6]
# Output: [1, 2, 3, 4, 5, 6]
```

**Strings &amp; Arrays quick results:**
```text
convert_ip("192.168.1.1")            -> 192[.]168[.]1[.]1
count_of("aaabbaaccc")               -> a3b2a2c3
count_of("aabbaaccc")                -> a2b2a2c3
shift("abc", 10)                     -> klm
frequent_number([50,60,60,50,20])    -> 60   (tie-breaks to highest mark via >=)
number_to_array(777)                 -> [7, 7, 7]
reverse-array ([1, 2, 3, 4][::-1])   -> [4, 3, 2, 1]
second_largest([4, 4, 3])            -> 3
count_digits(40947777)               -> 8
reverse_string("code")               -> edoc
total_n([1, [2, 3], [4, 5], 6])      -> 21
subsets([1, 2, 3, 4])                -> 16 subsets (2^4 power set)
```

**Centered Pyramid preview ([`3-Patterns/middle_pyramid.py`](./3-Patterns/middle_pyramid.py), `n = 5`):**
```text
    *
   ***
  *****
 *******
*********
```

</details>

<img src="./assets/section-divider.svg" alt="" width="100%">

## Repository Structure

```text
DSA-Journey/
└── Rohit/
    ├── Day-01/                                 # Bytecode disassembly (dis)
    │   ├── helper.py
    │   └── main.py
    ├── Day-02/                                 # Object memory profiling (sys.getsizeof)
    │   └── main.py
    ├── Day-03/                                 # Call stack & frame inspection (inspect/traceback)
    │   └── main.py
    ├── Day-04/                                 # Single-pass second largest element
    │   └── main.py
    ├── Day-05/                                 # Digits, linear search, recursive reversal
    │   ├── count_digits.py
    │   ├── element_found_index.py
    │   └── reverse_string_recursion.py
    ├── 1-Array/                                # Array manipulation & frequency counting
    │   ├── frequent_number_count.py
    │   ├── num_to_arr.py
    │   └── reverse-array.py
    ├── 2-Recursion/                            # Recursive traversal, backtracking, divide & conquer
    │   ├── Tab47 - Recursion Practice Sheet.pdf
    │   ├── array-sum.py
    │   ├── flatten-list.py
    │   ├── hanoi.py
    │   └── subset-of-array.py
    ├── 3-Patterns/                             # Nested-loop star pattern drills
    │   ├── hallow_traingle.py
    │   ├── inverted_pyramid.py
    │   ├── middle_pyramid.py
    │   ├── pyramid.py
    │   └── rhombus.py
    ├── 4-String/                               # String transformation, RLE, Caesar cipher
    │   ├── convert-ip.py
    │   ├── count-of-coming-string.py
    │   ├── last-word-index.py                  # (In progress)
    │   └── shift_letters.py
    ├── 5-Linked-List/                          # Singly linked list Node & operations
    │   └── implementation.py
    ├── assets/                                 # 9 self-contained 3D animated SVGs
    │   ├── complexity-3d.svg
    │   ├── dsa-banner.svg
    │   ├── dsa-footer.svg
    │   ├── learning-path.svg
    │   ├── linked-list-3d.svg
    │   ├── practice-workflow.svg
    │   ├── recursion-hanoi-3d.svg
    │   ├── section-divider.svg
    │   └── stats-hud.svg
    ├── src/
    │   └── rohit/
    │       └── __init__.py
    ├── main.py
    ├── pyproject.toml
    ├── requirements.txt
    ├── test.py                                 # Scratchpad for quick experiments
    ├── uv.lock
    └── README.md
```

<img src="./assets/section-divider.svg" alt="" width="100%">

## Complete Module Catalog

### Tier 01 — Daily Python Foundations (`Day-01`–`Day-05`)

| Day | File(s) | Core Focus | Time | Space | Status |
|:-:|---|---|:-:|:-:|:-:|
| **01** | [`helper.py`](./Day-01/helper.py), [`main.py`](./Day-01/main.py) | Module imports &amp; `dis.dis(add)` CPython bytecode disassembly | `O(1)` | `O(1)` | ✅ Done |
| **02** | [`main.py`](./Day-02/main.py) | Memory sizing via `sys.getsizeof` on primitives, growing lists (`0–100`), `dict`, `set` | `O(n)` | `O(n)` | ✅ Done |
| **03** | [`main.py`](./Day-03/main.py) | Walking live stack frames (`inspect.currentframe()`); commented `traceback` demos | `O(d)` | `O(d)` | ✅ Done |
| **04** | [`main.py`](./Day-04/main.py) | `second_largest(nums)` single-pass tracking (non-negative inputs) | `O(n)` | `O(1)` | ✅ Done |
| **05** | [`count_digits.py`](./Day-05/count_digits.py) | Recursive base-10 digit counting (`n // 10`) | `O(log n)` | `O(log n)` | ✅ Done |
| **05** | [`element_found_index.py`](./Day-05/element_found_index.py) | Linear search returning matched index (`target = 6`) | `O(n)` | `O(1)` | ✅ Done |
| **05** | [`reverse_string_recursion.py`](./Day-05/reverse_string_recursion.py) | Typed &amp; documented recursive string reversal | `O(n²)` | `O(n²)` | ✅ Done |

### Tier 02 — Topic Modules (`1-Array`–`5-Linked-List`)

#### `1-Array` — Arrays &amp; Frequency Counting

| Exercise | File | Concepts | Time | Space | Status |
|:--|:--|:--|:-:|:-:|:-:|
| Reverse an array | [`reverse-array.py`](./1-Array/reverse-array.py) | Slice reversal (`nums[::-1]`) | `O(n)` | `O(n)` | ✅ Done |
| Most frequent mark | [`frequent_number_count.py`](./1-Array/frequent_number_count.py) | Fixed-size count table (`0–100`), highest-mark tie-break (`>=`) | `O(n + k)` | `O(k)` | ✅ Done |
| Number to digit array | [`num_to_arr.py`](./1-Array/num_to_arr.py) | Integer → `str` iteration → `list[int]` | `O(d)` | `O(d)` | ✅ Done |

> Here `k = 101` (valid mark range `0–100`) and `d` is the number of digits in `n`.

#### `2-Recursion` — Nested Structures, Backtracking &amp; Divide-and-Conquer

| Exercise | File | Concepts | Time | Space | Status |
|:--|:--|:--|:-:|:-:|:-:|
| Nested list sum | [`array-sum.py`](./2-Recursion/array-sum.py) | Recursive descent with `isinstance(item, list)` | `O(N)` | `O(D)` | ✅ Done |
| Flatten nested list | [`flatten-list.py`](./2-Recursion/flatten-list.py) | Shared accumulator (`output`) vs. naive concatenation | `O(N)` | `O(N + D)` | ✅ Done |
| Power set / subsets | [`subset-of-array.py`](./2-Recursion/subset-of-array.py) | Backtracking include/exclude (`append` + `pop`) | `O(n · 2ⁿ)` | `O(n · 2ⁿ)` | ✅ Done |
| Tower of Hanoi | [`hanoi.py`](./2-Recursion/hanoi.py) | Divide and conquer (`2ⁿ − 1` moves) | `O(2ⁿ)` | `O(n)` | ⚠️ Typo on last line* |
| Practice sheet | [`Tab47 - Recursion Practice Sheet.pdf`](<./2-Recursion/Tab47 - Recursion Practice Sheet.pdf>) | Curated recursion reference problems | — | — | 📄 Reference |

> *`N` = total elements across all nesting levels, `D` = max nesting depth. `hanoi.py` is missing the closing `)` on line 12 (`hanoi(2, "A", "B", "C"`).*

#### `3-Patterns` — Nested-Loop Geometry

| Exercise | File | Concepts | Time | Space | Status |
|:--|:--|:--|:-:|:-:|:-:|
| Half pyramid | [`pyramid.py`](./3-Patterns/pyramid.py) | Interactive input, growing inner loop | `O(n²)` | `O(1)` | ✅ Done |
| Inverted pyramid | [`inverted_pyramid.py`](./3-Patterns/inverted_pyramid.py) | Interactive input, shrinking inner loop (`n - i`) | `O(n²)` | `O(1)` | ✅ Done |
| Centered pyramid | [`middle_pyramid.py`](./3-Patterns/middle_pyramid.py) | Leading spaces (`n - i - 1`), odd widths (`2i + 1`) | `O(n²)` | `O(1)` | ✅ Done |
| Square / rhombus grid | [`rhombus.py`](./3-Patterns/rhombus.py) | Rectangular `n × n` star grid | `O(n²)` | `O(1)` | ✅ Done |
| Combined pyramid | [`hallow_traingle.py`](./3-Patterns/hallow_traingle.py) | Multi-loop composition (note: prints trailing `None`; 2nd loop reuses `i`) | `O(n²)` | `O(1)` | ✅ Done |

#### `4-String` — Transformation, Compression &amp; Ciphers

| Exercise | File | Concepts | Time | Space | Status |
|:--|:--|:--|:-:|:-:|:-:|
| Defang IPv4 address | [`convert-ip.py`](./4-String/convert-ip.py) | List buffer accumulation + `"".join(...)` | `O(n)` | `O(n)` | ✅ Done |
| Run-length encoding | [`count-of-coming-string.py`](./4-String/count-of-coming-string.py) | Consecutive character run counting (`aaabbaaccc` → `a3b2a2c3`) | `O(n)` | `O(n)` | ✅ Done |
| Caesar letter shift | [`shift_letters.py`](./4-String/shift_letters.py) | Alphabet indexing + modular wraparound `(pos + k) % 26` | `O(n)` | `O(n)` | ✅ Done |
| Last word index | [`last-word-index.py`](./4-String/last-word-index.py) | Reverse traversal / word boundary detection | — | — | 🚧 In Progress |

#### `5-Linked-List` — Pointer-Based Structures

| Exercise | File | Concepts | Time | Space | Status |
|:--|:--|:--|:-:|:-:|:-:|
| Singly linked list | [`implementation.py`](./5-Linked-List/implementation.py) | `Node(value, name)`, `print_list`, `find_list`, `list_len`, `get_value` | `O(n)` / op | `O(1)`–`O(n)` | ✅ Done |

<img src="./assets/section-divider.svg" alt="" width="100%">

## Big-O Complexity Observatory

<div align="center">
  <img src="./assets/complexity-3d.svg" alt="3D Big-O Complexity Observatory" width="100%">
</div>

| Class | Growth Pattern | Typical Algorithm | Example in This Repo |
|:-:|---|---|---|
| `O(1)` | Constant | Direct index lookup, arithmetic, single bytecode op | [`Day-01/helper.py`](./Day-01/helper.py) |
| `O(log n)` | Logarithmic | Halving / base-10 digit reduction per step | [`Day-05/count_digits.py`](./Day-05/count_digits.py) |
| `O(n)` | Linear | Single pass over list, string, or linked list | [`5-Linked-List/implementation.py`](./5-Linked-List/implementation.py), [`4-String/count-of-coming-string.py`](./4-String/count-of-coming-string.py) |
| `O(n log n)` | Log-linear | Merge Sort, Heap Sort, Timsort *(upcoming)* | *Planned in Searching &amp; Sorting* |
| `O(n²)` | Quadratic | Nested loops over `n` rows × `n` cols; repeated slicing | [`3-Patterns/`](./3-Patterns/), [`Day-05/reverse_string_recursion.py`](./Day-05/reverse_string_recursion.py) |
| `O(2ⁿ)` | Exponential | Include/exclude power sets, unmemoized branching | [`2-Recursion/subset-of-array.py`](./2-Recursion/subset-of-array.py), [`2-Recursion/hanoi.py`](./2-Recursion/hanoi.py) |

<img src="./assets/section-divider.svg" alt="" width="100%">

## Getting Started

### Prerequisites

- **Python `3.13+`** (configured in [`.python-version`](./.python-version) and [`pyproject.toml`](./pyproject.toml))
- **`uv`** *(recommended)* or standard `venv` + `pip`
- **Git**

### Clone &amp; Environment Setup

```bash
git clone https://github.com/rohitlonkar2006/DSA-Journey.git
cd DSA-Journey/Rohit
```

<details open>
<summary><strong>Option A — Fast setup with <code>uv</code> (Recommended)</strong></summary>

```bash
uv sync
uv run python main.py
```

</details>

<details>
<summary><strong>Option B — Standard <code>venv</code> + <code>pip</code></strong></summary>

Create the virtual environment:

```bash
python -m venv .venv
```

Activate it:

```powershell
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

</details>

### Run Exercises Across Modules

```bash
# Foundations (Tier 01)
python Day-01/main.py
python Day-02/main.py
python Day-03/main.py
python Day-04/main.py
python Day-05/reverse_string_recursion.py

# Arrays, Recursion & Patterns
python 1-Array/frequent_number_count.py
python 2-Recursion/flatten-list.py
python 2-Recursion/subset-of-array.py
python 3-Patterns/middle_pyramid.py

# Strings & Linked Lists
python 4-String/convert-ip.py
python 4-String/count-of-coming-string.py
python 4-String/shift_letters.py
python 5-Linked-List/implementation.py
```

### Quick Troubleshooting Notes

| File | Note |
|:--|:--|
| [`2-Recursion/hanoi.py`](./2-Recursion/hanoi.py) | Line 12 currently omits the closing `)` on `hanoi(2, "A", "B", "C"`; add `)` before executing locally. |
| [`4-String/last-word-index.py`](./4-String/last-word-index.py) | Work in progress (prints `None` until the loop and return statement are added). |
| [`3-Patterns/pyramid.py`](./3-Patterns/pyramid.py), [`inverted_pyramid.py`](./3-Patterns/inverted_pyramid.py) | Prompt for interactive `input()` integer height from stdin. |
| [`3-Patterns/middle_pyramid.py`](./3-Patterns/middle_pyramid.py), [`rhombus.py`](./3-Patterns/rhombus.py), [`hallow_traingle.py`](./3-Patterns/hallow_traingle.py) | Wrapped in `print(...)` even though they print directly, so Python outputs a trailing `None`. |
| [`Day-05/element_found_index.py`](./Day-05/element_found_index.py) | Returns `None` instead of `-1` when `target` is absent (add `return found` after the loop if testing misses). |

<img src="./assets/section-divider.svg" alt="" width="100%">

## Practice Standards &amp; Edge-Case Checklist

- Write clear, readable Python with descriptive variable and function names.
- Prefer `"".join(parts)` over repeated string concatenation inside loops.
- Separate **input**, **core logic**, and **output** so functions are easy to test.
- Always document **time complexity** and **auxiliary space complexity**.
- Re-solve earlier problems after 1 week and 1 month to verify retention.

<details>
<summary><strong>Edge-Case Test Checklist (Before Committing Any Solution)</strong></summary>

- [ ] Empty input (`""`, `[]`, `head = None`)
- [ ] Single element (`[42]`, `"a"`, single-node list)
- [ ] Duplicates &amp; ties (e.g., `[4, 4, 3]` or equal frequencies)
- [ ] Negative numbers, zero, and boundary values (`0` and `100` for marks)
- [ ] Target absent / out-of-range lookup
- [ ] Wraparound &amp; large shifts (`k = 0`, `k = 26`, `k = 1000` in Caesar cipher)
- [ ] Deeply nested structures (recursion depth safety)

</details>

<img src="./assets/section-divider.svg" alt="" width="100%">

## Progress Tracker

| Stage | Progress | Count | Status |
|:--|:--|:-:|---|
| Python Fundamentals (`Day-01` – `Day-05`) | `██████████` 100% | 8 files | ✅ Practiced |
| Pattern Printing (`3-Patterns`) | `██████████` 100% | 5 files | ✅ Practiced |
| Arrays (`1-Array`) | `██████░░░░` 60% | 3 files | 🔄 In Progress |
| Recursion (`2-Recursion`) | `███████░░░` 70% | 4 py + PDF | 🔄 In Progress |
| Strings (`4-String`) | `███████░░░` 75% | 3 done · 1 WIP | 🔄 In Progress |
| Linked Lists (`5-Linked-List`) | `███░░░░░░░` 30% | 1 file (4 ops) | 🆕 Started |
| Searching &amp; Sorting | `░░░░░░░░░░` 0% | — | ⏳ Upcoming |
| Stacks &amp; Queues | `░░░░░░░░░░` 0% | — | ⏳ Upcoming |
| Trees &amp; Graphs | `░░░░░░░░░░` 0% | — | ⏳ Upcoming |
| Dynamic Programming | `░░░░░░░░░░` 0% | — | ⏳ Upcoming |

<details>
<summary><strong>Planned Next Milestones</strong></summary>

- [ ] Finish [`4-String/last-word-index.py`](./4-String/last-word-index.py) and add palindrome / anagram / sliding-window string drills
- [ ] Fix missing `)` in [`2-Recursion/hanoi.py`](./2-Recursion/hanoi.py) and add memoization intro (Fibonacci / climbing stairs)
- [ ] Expand [`5-Linked-List/`](./5-Linked-List/) with insertion, deletion, reversal, middle node (fast/slow pointers), and cycle detection
- [ ] Add `6-Searching-Sorting/` (Binary Search, Bubble, Selection, Insertion, Merge, Quick Sort)
- [ ] Add `7-Stack-Queue/`, `8-Trees-Graphs/`, and `9-Dynamic-Programming/`
- [ ] Add automated `pytest` unit tests covering edge cases for every completed module

</details>

<img src="./assets/section-divider.svg" alt="" width="100%">

## Contributing

Contributions that add clear explanations, edge-case coverage, complexity notes, or new topic exercises are welcome!

1. **Fork** the repository.
2. **Create a branch**: `git checkout -b feat/<topic-or-problem>`.
3. **Keep layout consistent**: place solutions inside the matching numbered topic folder (`1-Array`, `2-Recursion`, etc.).
4. **Verify locally**: run the script against normal, empty, and boundary cases before committing.
5. **Open a Pull Request** describing the approach, complexity, and sample output.

<br/>

<div align="center">

<img src="./assets/dsa-footer.svg" alt="Keep solving. Keep visualizing. Keep improving." width="100%">

</div>
