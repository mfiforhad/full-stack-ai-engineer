# DAY-024 resources

- [Python tutorial: dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries): keyed lookup and `get()`.
- [Python tutorial: sets](https://docs.python.org/3/tutorial/datastructures.html#sets): uniqueness and membership.
- [Python glossary: hashable](https://docs.python.org/3/glossary.html#term-hashable): which objects can be keys or set elements.
- [Mapping types: dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict): `get()`, `setdefault()` and mapping operations.
- [Set types](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset): set operations and membership.

Checked with Python 3.13.7 on 2026-12-16.

```bash
python book/stage-a-foundations/m03-python-engineering/day-024/starter/index_demo.py
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-024/tests -v
python -m unittest discover -s labs/lab-024 -v
```

Use a dictionary when you need to look up values by key. Use a set when you need uniqueness or repeated membership tests.
