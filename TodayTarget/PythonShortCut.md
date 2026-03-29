# 🐍 Python Data Types & Variable Shortcuts

## 🔹 Variable Basics

| Task | Syntax / Example | Notes |
|------|------------------|-------|
| Declare variable | `x = 10` | No type declaration needed |
| Multiple assignment | `a, b, c = 1, 2, 3` | Assign multiple values |
| Same value to multiple vars | `x = y = z = 5` | All point to same object |
| Swap values | `x, y = y, x` | Pythonic swap |
| Type check | `type(x)` | Returns the data type |
| Type casting | `int("5")`, `float("5.2")`, `str(5)` | Convert between types |

---

## 🔹 Core Data Types

| Type | Example | Description | Shortcut Notes |
|------|----------|--------------|----------------|
| **int** | `a = 10` | Integer number | Whole numbers |
| **float** | `b = 3.14` | Decimal number | Floating-point precision |
| **complex** | `c = 2 + 3j` | Complex number | Real + imaginary |
| **str** | `s = "Hello"` | String (text) | `" "`, `' '`, or `''' '''` |
| **bool** | `flag = True` | Boolean value | `True` / `False` |
| **list** | `nums = [1, 2, 3]` | Ordered, mutable | Use `append()`, `remove()` |
| **tuple** | `point = (2, 4)` | Ordered, immutable | Faster than lists |
| **set** | `unique = {1, 2, 3}` | Unordered, unique elements | Supports set ops |
| **dict** | `user = {"name": "Ali", "age": 22}` | Key-value pairs | Access via `user["name"]` |
| **NoneType** | `x = None` | Null/empty value | Represents “nothing” |

---

## 🔹 Quick Type Conversions

```python
int("10")      # '10' → 10
float("3.5")   # '3.5' → 3.5
str(100)       # 100 → '100'
list("abc")    # 'abc' → ['a', 'b', 'c']
tuple([1, 2])  # [1,2] → (1,2)
set([1, 2, 2]) # [1,2,2] → {1,2}
dict([(1, "a"), (2, "b")]) # → {1:'a', 2:'b'}



# 🐍 Python Input & Variable Shortcuts

## 🔹 Basic Input

| Task | Code | Notes |
|------|------|-------|
| Take input | `name = input("Enter your name: ")` | Always returns a **string** |
| Print variable | `print(name)` | Display output |
| Inline input + print | `print(input("Name: "))` | Quick test |
| Prompt with no message | `data = input()` | Silent prompt |

---

## 🔹 Type Casting Input

> 🧠 `input()` always returns a **string**, so you must cast to other types when needed.

| Data Type | Example | Output |
|------------|----------|---------|
| Integer input | `age = int(input("Enter age: "))` | Converts string to int |
| Float input | `price = float(input("Enter price: "))` | Converts to float |
| String input | `city = str(input("Enter city: "))` | Redundant (default) |
| Boolean input | `flag = input("True/False: ") == "True"` | Converts string to bool |
| Complex input | `z = complex(input("Enter complex: "))` | e.g., `2+3j` |

---

## 🔹 Multiple Inputs (Shortcuts)

| Task | Code | Notes |
|------|------|-------|
| Two inputs on one line | `a, b = input("Enter two: ").split()` | Splits by space |
| Convert to integers | `a, b = map(int, input("Enter two: ").split())` | Type cast all |
| Convert to floats | `x, y = map(float, input("Enter two: ").split())` | Same for float |
| List input | `nums = list(map(int, input("Enter numbers: ").split()))` | Space-separated numbers into list |
| Custom separator | `vals = input("CSV: ").split(",")` | Splits by comma |

---

## 🔹 Quick Examples

```python
# Example 1: Simple input
name = input("Enter your name: ")
print("Hello", name)

# Example 2: Integer input
age = int(input("Enter your age: "))
print("Next year you'll be", age + 1)

# Example 3: Multiple integer inputs
a, b = map(int, input("Enter two numbers: ").split())
print("Sum =", a + b)

# Example 4: List of numbers
nums = list(map(int, input("Enter numbers: ").split()))
print("You entered:", nums)


# 🎲 Python `random` Module — All Shortcuts & Cheat Sheet

## 🔹 Importing Module

```python
import random                # Standard import
from random import *          # Import all functions
from random import randint    # Import specific function


| Function                         | Example                      | Description                                 |
| -------------------------------- | ---------------------------- | ------------------------------------------- |
| `random()`                       | `random.random()`            | Returns float in range **[0.0, 1.0)**       |
| `uniform(a, b)`                  | `random.uniform(1, 10)`      | Float between **a** and **b**               |
| `randint(a, b)`                  | `random.randint(1, 6)`       | Integer between **a** and **b** (inclusive) |
| `randrange(start, stop[, step])` | `random.randrange(0, 10, 2)` | Integer from range                          |
| `getrandbits(k)`                 | `random.getrandbits(8)`      | Random integer with **k** bits              |



| Function            | Example                          | Description                                    |
| ------------------- | -------------------------------- | ---------------------------------------------- |
| `choice(seq)`       | `random.choice([1, 2, 3])`       | Random element from sequence                   |
| `choices(seq, k=n)` | `random.choices([1, 2, 3], k=5)` | List of `k` random elements (with replacement) |
| `sample(seq, k)`    | `random.sample([1, 2, 3, 4], 2)` | Random sample without replacement              |
| `shuffle(seq)`      | `random.shuffle(deck)`           | Shuffle a list **in place**                    |


| Function                      | Example                          | Description                    |
| ----------------------------- | -------------------------------- | ------------------------------ |
| `betavariate(alpha, beta)`    | `random.betavariate(1, 2)`       | Beta distribution              |
| `expovariate(lambd)`          | `random.expovariate(1/10)`       | Exponential distribution       |
| `gammavariate(alpha, beta)`   | `random.gammavariate(2, 5)`      | Gamma distribution             |
| `gauss(mu, sigma)`            | `random.gauss(0, 1)`             | Gaussian (Normal) distribution |
| `normalvariate(mu, sigma)`    | `random.normalvariate(0, 1)`     | Normal distribution            |
| `lognormvariate(mu, sigma)`   | `random.lognormvariate(0, 0.25)` | Log-normal distribution        |
| `triangular(low, high, mode)` | `random.triangular(1, 10, 3)`    | Triangular distribution        |
| `vonmisesvariate(mu, kappa)`  | `random.vonmisesvariate(0, 4)`   | Circular data distribution     |
| `paretovariate(alpha)`        | `random.paretovariate(2)`        | Pareto distribution            |
| `weibullvariate(alpha, beta)` | `random.weibullvariate(1, 1.5)`  | Weibull distribution           |


| Function          | Example                     | Description                               |
| ----------------- | --------------------------- | ----------------------------------------- |
| `seed(a=None)`    | `random.seed(42)`           | Set seed for reproducible results         |
| `seed()`          | `random.seed()`             | Initialize from system time/random source |
| `getstate()`      | `state = random.getstate()` | Capture current state                     |
| `setstate(state)` | `random.setstate(state)`    | Restore previous random state             |

# ⚡ Python Decision Control — Shortcuts & Cheat Sheet

## 🔹 Basic Syntax

```python
if condition:
    # code block
elif another_condition:
    # code block
else:
    # code block

| Type         | Example                                                                | Description              |
| ------------ | ---------------------------------------------------------------------- | ------------------------ |
| Simple if    | `if x > 0: print("Positive")`                                          | Executes if true         |
| If-else      | `if x % 2 == 0: print("Even") else: print("Odd")`                      | Two-way decision         |
| If-elif-else | `if x > 0: print("Pos") elif x == 0: print("Zero") else: print("Neg")` | Multi-way branching      |
| Nested if    | `if x > 0: if x < 10: print("1-9")`                                    | Condition inside another |


| Shortcut                   | Example                                      | Description                |
| -------------------------- | -------------------------------------------- | -------------------------- |
| Inline `if`                | `print("Even") if x%2==0 else print("Odd")`  | One-line if-else           |
| Return in one line         | `return "Pass" if marks >= 40 else "Fail"`   | Common in functions        |
| Assign in one line         | `status = "Adult" if age >= 18 else "Minor"` | Conditional assignment     |
| Inline `if` without `else` | `if cond: action()`                          | Single statement condition |


| Operator | Example                | Meaning               |
| -------- | ---------------------- | --------------------- |
| `and`    | `if x > 0 and x < 10:` | Both conditions true  |
| `or`     | `if x < 0 or y < 0:`   | Either condition true |
| `not`    | `if not is_valid:`     | Negates condition     |


| Operator | Example                | Meaning               |
| -------- | ---------------------- | --------------------- |
| `and`    | `if x > 0 and x < 10:` | Both conditions true  |
| `or`     | `if x < 0 or y < 0:`   | Either condition true |
| `not`    | `if not is_valid:`     | Negates condition     |
