# PY-01 Python fundamentals

## Run the lesson

From the repository root, use the existing virtual environment.

```sh
.venv/bin/python --version
.venv/bin/python lessons/py-01/transaction_analyzer.py
for script in lessons/py-01/*.py; do
    .venv/bin/python "$script" || exit 1
done
```

## Types and names

Python is dynamically typed. Objects have types, and a name can be rebound to an object of another type. Type hints document expectations for readers and static checkers. Python itself generally leaves annotations unenforced at runtime.

| Type | Example | Meaning |
| --- | --- | --- |
| `int` | `500` | Integer |
| `float` | `19.95` | Floating-point number |
| `str` | `"Food"` | Text |
| `bool` | `True` | Boolean value |
| `NoneType` | `None` | Represents absence of a value |

```python
value = 101
value = "pending"  # Rebind the name to a string
transaction_id: int = 101
```

See [variables.py](variables.py) for runtime types and an intentional annotation mismatch.

## Collections and cost

| Collection | Properties | Common operations and CPython costs |
| --- | --- | --- |
| [List](lists.py) | Ordered, mutable sequence that allows duplicates | Indexing O(1), `append()` amortized O(1), end `pop()` O(1), `insert()`, `remove()` and membership O(n) |
| [Tuple](tuples.py) | Ordered, immutable sequence that supports unpacking | Indexing O(1), `count()`, `index()` and membership O(n) worst case |
| [Dictionary](dictionaries.py) | Mutable mapping with insertion order and unique, hashable keys | Lookup, `get()`, assignment and deletion average O(1), iterating through `items()` O(n) |
| [Set](sets.py) | Mutable collection of unique, hashable members with no guaranteed iteration order | Membership, `add()` and `discard()` average O(1). Use `\|`, `&` and `-` for union, intersection and difference |

Here `n` is the collection size. Hash collisions can make individual dictionary and set operations O(n). Use `d.get(key, default)` for a fallback and `d[key]` when a missing key should raise `KeyError`. A one-item tuple needs a trailing comma, as in `(101,)`.

### Sorting, slicing and deduplication

A slice uses `start:stop:step` with an exclusive stop. Negative indices count from the end. A list slice of `k` items makes a shallow list in O(k) time. Both sorts are stable and take O(n log n) time in the worst case in CPython. Both support `key=` and `reverse=`.

```python
amounts = [500, 200, 800, 100]
last_three = amounts[-3:]       # [200, 800, 100]
ascending = sorted(amounts)    # Returns a new list
amounts.sort(reverse=True)      # Updates amounts in place and returns None

ids = [102, 101, 102, 103]
unique_ids = list(dict.fromkeys(ids))  # [102, 101, 103]
```

For hashable items, `dict.fromkeys()` keeps the first occurrence of each key. To do the same in a loop, use a set for membership checks and append each new item to a result list. Both approaches take O(n) expected time and O(u) extra space for `u` distinct items.

## Mutability, identity and copying

Assignment creates another reference to the same object. Use `is` for identity and `==` for equality. Lists, dictionaries and sets can change in place. A tuple's slots are fixed, but an object referenced by a slot can still be mutable.

```python
from copy import deepcopy

original = {"categories": ["Food"]}
alias = original
shallow = original.copy()
deep = deepcopy(original)

original["categories"].append("Travel")
assert alias is original
assert shallow is not original and shallow == original
assert deep["categories"] == ["Food"]
```

A shallow copy creates a new outer container and shares its nested objects. A deep copy recursively copies nested mutable containers in this example. See [mutability.py](mutability.py).

## Control flow and comprehensions

`if` / `elif` / `else` executes the first matching branch. A `for` loop iterates over items, `enumerate()` also gives each index, and `while` repeats as long as a condition is true. Use `break` to exit a loop and `continue` to skip to the next iteration.

```python
amounts = [499, 500, 1000, 1001]
for index, amount in enumerate(amounts):
    if amount > 1000:
        bucket = "High"
    elif amount >= 500:
        bucket = "Medium"
    else:
        bucket = "Low"
    print(index, bucket)

high_amounts = [amount for amount in amounts if amount > 1000]
amount_by_index = {index: amount for index, amount in enumerate(amounts)}
```

List comprehensions produce items. Dictionary comprehensions produce key-value pairs, with the last value winning when keys repeat. [control_flow.py](control_flow.py) reports High 3, Medium 1 and Low 2 for its sample. The boundary cases are 499 → Low, 500 → Medium, 1000 → Medium and 1001 → High. See [comprehensions.py](comprehensions.py) for filtering and transformations.

## Transaction Analyzer final exercise

[transaction_analyzer.py](transaction_analyzer.py) combines the lesson concepts using five sample transactions.

| Task | Expected result |
| --- | --- |
| Sum the amounts | `5500` |
| Deduplicate categories in first-seen order | `Food`, `Travel`, `Shopping` |
| Filter amounts strictly above `1000` with a list comprehension | IDs `102`, `103`, `105` |
| Build an ID-to-transaction dictionary | IDs `101` through `105` map to complete records |
| Accumulate totals with a dictionary and loop | Food `800`, Travel `2700`, Shopping `2000` |
| Change one amount in a deep copy | Copy changes to `999` and original stays at `500` |

## Interview questions

1. What happens at runtime if you assign a string to a name annotated as `int`?
2. When would you choose a tuple, dictionary or set over a list?
3. Why is set membership usually faster than list membership? What does amortized O(1) mean for list append?
4. What do `amounts[-3:]`, `sorted(amounts)` and `amounts.sort()` return?
5. How would you remove duplicates while preserving the first occurrence of each item?
6. How do `is` and `==` differ? What happens to a nested list when you make a shallow copy?
7. How would you test both sides of each classification cutoff? When would a loop be clearer than a comprehension?

## References

- Python documentation on [built-in types](https://docs.python.org/3/library/stdtypes.html), [type hints](https://docs.python.org/3/library/typing.html) and the [data model](https://docs.python.org/3/reference/datamodel.html)
- Python tutorial on [data structures and comprehensions](https://docs.python.org/3/tutorial/datastructures.html) and [control flow](https://docs.python.org/3/tutorial/controlflow.html)
- Python documentation on [sorting](https://docs.python.org/3/howto/sorting.html) and [shallow and deep copying](https://docs.python.org/3/library/copy.html)
- Python Wiki reference for [CPython collection time complexity](https://wiki.python.org/moin/TimeComplexity)
