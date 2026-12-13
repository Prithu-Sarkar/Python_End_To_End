<div align="center">

# Python Portfolio

### A Structured Collection of Python Concepts, from Fundamentals to Advanced Topics

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Maintained-brightgreen?style=for-the-badge)
![PRs](https://img.shields.io/badge/PRs-Welcome-blue?style=for-the-badge)

**Author:** [Prithu Sarkar](https://github.com/prithusarkar)

</div>

---

## Table of Contents

1. [Overview](#overview)
2. [Repository Structure](#repository-structure)
3. [Topics Covered](#topics-covered)
4. [Advanced Concept Highlights](#advanced-concept-highlights)
   - [Iterators](#1-iterators)
   - [Generators](#2-generators)
   - [Decorators](#3-decorators)
   - [Context Managers](#4-context-managers)
   - [Multithreading](#5-multithreading)
   - [SQLite Integration](#6-sqlite-integration)
   - [Logging](#7-logging)
   - [Memory Management](#8-memory-management)
5. [Getting Started](#getting-started)
6. [Learning Path](#learning-path)
7. [Contributing](#contributing)
8. [License](#license)
9. [Author](#author)

---

## Overview

This repository is a structured portfolio of Python programming concepts. It progresses from foundational syntax to advanced language features, with each topic presented as a self-contained module containing commented, executable examples.

The repository is intended to serve as:

- A systematic reference for core and advanced Python concepts.
- A demonstration of clean, idiomatic, and well-documented Python code.
- A revision resource for academic study and technical interviews.

All content is restricted to Python and its standard library, unless stated otherwise.

---

## Repository Structure

```text
python-portfolio/
│
├── 01_basics/
│   ├── variables_and_data_types.py
│   ├── operators.py
│   ├── input_output.py
│   ├── conditional_statements.py
│   ├── loops.py
│   ├── functions.py
│   ├── lambda_map_filter_reduce.py
│   ├── exception_handling.py
│   └── modules_and_packages.py
│
├── 02_data_types/
│   ├── numeric_types.py
│   ├── strings.py
│   ├── type_casting.py
│   ├── mutable_vs_immutable.py
│   └── type_hints.py
│
├── 03_data_structures/
│   ├── lists.py
│   ├── tuples.py
│   ├── sets.py
│   ├── dictionaries.py
│   ├── comprehensions.py
│   ├── collections_module.py
│   ├── stack_and_queue.py
│   ├── linked_list.py
│   └── heapq_and_bisect.py
│
├── 04_oop/
│   ├── classes_and_objects.py
│   ├── encapsulation.py
│   ├── inheritance_types.py
│   ├── polymorphism.py
│   ├── abstraction.py
│   ├── class_static_instance_methods.py
│   ├── magic_methods.py
│   ├── composition_and_aggregation.py
│   ├── dataclasses_demo.py
│   └── metaclasses.py
│
├── 05_advanced_concepts/
│   ├── iterators.py
│   ├── generators.py
│   ├── decorators.py
│   ├── context_managers.py
│   ├── closures.py
│   └── descriptors_and_properties.py
│
├── 06_file_handling/
│   ├── text_files.py
│   ├── csv_handling.py
│   ├── json_handling.py
│   ├── binary_files.py
│   ├── pickle_serialization.py
│   └── pathlib_and_os.py
│
├── 07_sqlite/
│   ├── connection_and_cursor.py
│   ├── crud_operations.py
│   ├── parameterized_queries.py
│   ├── transactions.py
│   └── joins_and_aggregation.py
│
├── 08_logging/
│   ├── basic_logging.py
│   ├── handlers_and_formatters.py
│   ├── rotating_file_handler.py
│   └── logging_configuration.py
│
├── 09_concurrency/
│   ├── threading_basics.py
│   ├── thread_synchronization.py
│   ├── thread_pool_executor.py
│   ├── multiprocessing_basics.py
│   └── asyncio_basics.py
│
├── 10_memory_management/
│   ├── reference_counting.py
│   ├── garbage_collection.py
│   ├── weak_references.py
│   ├── slots_optimization.py
│   └── memory_profiling.py
│
├── .gitignore
├── LICENSE
├── requirements.txt
└── README.md
```

---

## Topics Covered

| No. | Module | Key Concepts |
|-----|--------|--------------|
| 01 | **Python Basics** | Syntax, variables, operators, control flow, functions, lambda, `map`/`filter`/`reduce`, exception handling, modules |
| 02 | **Data Types** | Numeric types, strings, type casting, mutability, type hints |
| 03 | **Data Structures** | List, tuple, set, dictionary, comprehensions, `collections`, stack, queue, linked list, `heapq`, `bisect` |
| 04 | **Object-Oriented Programming** | Classes, encapsulation, inheritance (all types), polymorphism, abstraction, magic methods, dataclasses, metaclasses |
| 05 | **Advanced Concepts** | Iterators, generators, decorators, context managers, closures, descriptors |
| 06 | **File Handling** | Text, CSV, JSON, binary files, `pickle`, `pathlib` |
| 07 | **SQLite** | Connections, CRUD, parameterized queries, transactions, joins |
| 08 | **Logging** | Log levels, handlers, formatters, rotating logs, configuration |
| 09 | **Concurrency** | Threading, synchronization, thread pools, multiprocessing, `asyncio` |
| 10 | **Memory Management** | Reference counting, garbage collection, weak references, `__slots__`, profiling |

### Object-Oriented Programming: Inheritance Types

The OOP module covers each form of inheritance supported by Python:

| Type | Description |
|------|-------------|
| Single | One child class derives from one parent class |
| Multiple | One child class derives from two or more parent classes |
| Multilevel | A class derives from a class which itself derives from another |
| Hierarchical | Multiple child classes derive from a single parent class |
| Hybrid | A combination of two or more of the above types |

The module additionally covers the four pillars of OOP: **encapsulation**, **abstraction**, **inheritance**, and **polymorphism** (including method overriding, operator overloading, and duck typing).

---

## Advanced Concept Highlights

The following snippets illustrate selected advanced concepts included in this repository.

### 1. Iterators

An iterator is an object that implements the `__iter__()` and `__next__()` methods of the iterator protocol.

```python
class Countdown:
    """Iterator that counts down from a given number to one."""

    def __init__(self, start: int):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


for number in Countdown(5):
    print(number)  # 5 4 3 2 1
```

### 2. Generators

Generators produce values lazily using the `yield` keyword, which makes them memory-efficient for large or infinite sequences.

```python
def fibonacci(limit: int):
    """Yield Fibonacci numbers less than the specified limit."""
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b


print(list(fibonacci(50)))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

# Generator expression: evaluated lazily, no intermediate list is created
squares = (n * n for n in range(1_000_000))
print(next(squares))  # 0
```

### 3. Decorators

Decorators modify or extend the behaviour of a function without altering its source code.

```python
import time
from functools import wraps


def execution_timer(func):
    """Measure and display the execution time of the wrapped function."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} executed in {elapsed:.6f} seconds")
        return result

    return wrapper


@execution_timer
def compute_sum(n: int) -> int:
    return sum(range(n))


compute_sum(10_000_000)
```

### 4. Context Managers

Context managers guarantee proper acquisition and release of resources through the `with` statement.

```python
from contextlib import contextmanager


@contextmanager
def managed_file(path: str, mode: str = "r"):
    """Open a file and ensure it is closed after use."""
    file = open(path, mode, encoding="utf-8")
    try:
        yield file
    finally:
        file.close()


with managed_file("sample.txt", "w") as f:
    f.write("Context managers ensure deterministic cleanup.")
```

### 5. Multithreading

Threads enable concurrent execution of I/O-bound tasks. Shared state must be protected using synchronization primitives such as `Lock`.

```python
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

counter = 0
lock = Lock()


def increment(times: int) -> None:
    global counter
    for _ in range(times):
        with lock:  # Ensures atomic update of the shared variable
            counter += 1


with ThreadPoolExecutor(max_workers=4) as executor:
    for _ in range(4):
        executor.submit(increment, 10_000)

print(f"Final counter value: {counter}")  # 40000
```

> **Note:** Because of the Global Interpreter Lock (GIL), threads do not provide parallelism for CPU-bound tasks in CPython. The `multiprocessing` module is recommended for such workloads.

### 6. SQLite Integration

Parameterized queries are used throughout to prevent SQL injection.

```python
import sqlite3

with sqlite3.connect("portfolio.db") as connection:
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            grade REAL
        )
        """
    )

    cursor.execute(
        "INSERT INTO students (name, grade) VALUES (?, ?)",
        ("Prithu Sarkar", 9.5),
    )

    cursor.execute("SELECT id, name, grade FROM students WHERE grade > ?", (9.0,))
    for row in cursor.fetchall():
        print(row)
```

### 7. Logging

The `logging` module is used in place of `print()` statements for production-grade diagnostics.

```python
import logging
from logging.handlers import RotatingFileHandler

logger = logging.getLogger("portfolio")
logger.setLevel(logging.DEBUG)

handler = RotatingFileHandler("app.log", maxBytes=1_048_576, backupCount=3)
handler.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
)
logger.addHandler(handler)

logger.info("Application started.")
logger.warning("Configuration file not found; using defaults.")
logger.error("Unable to establish a database connection.")
```

### 8. Memory Management

CPython manages memory through reference counting, supplemented by a cyclic garbage collector.

```python
import gc
import sys
import weakref


class Node:
    pass


a = Node()
print(sys.getrefcount(a))  # Reference count (includes the temporary argument reference)

# A weak reference does not increase the reference count
ref = weakref.ref(a)
print(ref() is a)  # True

del a
print(ref())  # None: the object has been reclaimed

# Manually trigger the cyclic garbage collector
print(f"Unreachable objects collected: {gc.collect()}")


# __slots__ reduces per-instance memory by eliminating the instance __dict__
class Point:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
```

---

## Getting Started

### Prerequisites

- Python **3.10** or higher
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/prithusarkar/python-portfolio.git

# Navigate to the project directory
cd python-portfolio

# (Optional) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies, if any
pip install -r requirements.txt
```

### Running a Module

```bash
python 05_advanced_concepts/generators.py
```

---

## Learning Path

The recommended order of study is as follows:

```text
Basics → Data Types → Data Structures → OOP → Advanced Concepts
      → File Handling → SQLite → Logging → Concurrency → Memory Management
```

Each directory is numbered to reflect this progression.

---

## Contributing

Contributions, corrections, and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/topic-name`
3. Commit changes with a clear message: `git commit -m "Add: topic description"`
4. Push the branch: `git push origin feature/topic-name`
5. Open a Pull Request.

Contributors are requested to adhere to [PEP 8](https://peps.python.org/pep-0008/) and to include docstrings and comments in all submitted code.

---

## License

This project is licensed under the **MIT License**. Refer to the [LICENSE](LICENSE) file for details.

---

## Author

<div align="center">

**Prithu Sarkar**

[![GitHub](https://img.shields.io/badge/GitHub-prithusarkar-181717?style=for-the-badge&logo=github)](https://github.com/prithusarkar)

*If this repository has been useful, please consider giving it a star.*

</div>
