# LAB-032 — Closures and a configurable decorator

**Day:** DAY-032  
**Project:** P-001 Personal Finance Manager

## Goal

Build reusable behaviour around a function without changing its normal contract.

## Tasks

1. Implement `make_label(prefix)` so the returned function remembers its prefix.
2. Implement `audit(label, events)` as a decorator factory.
3. The wrapper must accept `*args` and `**kwargs`, call the original function and return its result.
4. Use `functools.wraps` to preserve metadata.
5. Record successful calls in the supplied list. Let exceptions propagate and do not record them as successful calls.

## Acceptance criteria

- Two closures retain different prefixes.
- Positional and keyword arguments work.
- Return values are unchanged.
- The original name and docstring are preserved.
- Exceptions propagate unchanged.
- Tests cover normal calls, keyword-only arguments and failures.

## Run

```bash
python -m unittest discover -s labs/lab-032 -v
```
