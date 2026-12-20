# LAB-009 — Variables, types and expressions

**Day:** DAY-009 · **Assessment:** A-002

## Task

Evaluate expressions by hand, then check them in the interpreter, including integer division and string concatenation. Create a typed transaction record and assert the expected type of each field.

## Independent extension

Find three expressions in a starter that rely on implicit coercion or unclear naming. Make the types explicit and explain the change.

## Acceptance

Test zero, negative and very large integer cents; empty and non-empty descriptions; and expression results. Divide by zero and concatenate text with an integer in a controlled example, then explain the exception.
- Run the tests and save the output.
- Add one test of your own.
- Explain the failure experiment and the fix.

Run: python -m unittest discover -s labs/lab-009 -v.
