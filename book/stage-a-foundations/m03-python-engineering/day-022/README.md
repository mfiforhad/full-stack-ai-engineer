---
day_id: DAY-022
title: "Strings, Unicode and formatting"
stage: A
module: 3
mandatory_disciplines: [D-005]
prerequisites: []
lesson_type: practice
related_projects: [P-001:M-02]
practical_exercises: [LAB-022]
assessment_ids: [A-003]
effort_hours: 5
status: DRAFTED
review_status: NOT_REVIEWED
reviewer: ""
review_date: ""
build_context: "P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02"
project_application: "Makes P-001 transaction descriptions and receipt lines readable and safe for names beyond plain ASCII."
transfer_from: "Prior build: DAY-021 (typed values become text)"
transfer_to: "DAY-081 - Internationalization: Unicode and locale formats"
recall_prompts:
  - "What does a string index count, and how is that different from UTF-8 bytes?"
  - "Why does an f-string make formatting easier to read than concatenation?"
  - "What causes a UnicodeDecodeError and what should you check first?"
integration_checkpoint: "Commit text_tools.py and the receipt examples; DAY-023 collects the formatted descriptions in a list."
failure_experiment: "Slice an encoded byte string instead of the text, decode with the wrong encoding, and explain the mojibake or UnicodeDecodeError before restoring text-level slicing."
---

# DAY-022 — Strings, Unicode and formatting

## 1. Context — the problem

A transaction description is not just a label. It appears in a receipt, a CSV export, a search result and a monthly report. It may contain an accented name, a currency symbol, an emoji or a line break that came from a pasted bank statement. If the program slices the wrong representation or formats amounts by hand, the output becomes unreadable or misleading.

This lesson builds the text layer for P-001. You will learn how Python stores text, how to take a safe slice, how to build a receipt line with an f-string, and why a character is not the same thing as a byte. The internationalization module later deepens locale rules; here you establish the foundation.

The work contributes to P-001:M-02, the validated Python module milestone. The functions you write are small enough to test directly and important enough to survive later packaging.

## 2. Measurable learning outcomes

- Slice and index transaction descriptions without losing Unicode characters.
- Format amounts, names and multilingual descriptions with f-strings.
- Explain the difference between text, its encoded bytes and a decoding error.

## 3. Prerequisites

- **DAY-021 — Python data types and truthiness.** You should be able to inspect a value with `type()`, reject `None` deliberately and explain why a string is not a number.
- A Python 3.13 environment and a terminal.
- The sample code from DAY-021, or the ability to create a new module.

No previous web or database experience is needed. You do not need a translation workflow for this lesson.

## 4. Key vocabulary

| Term | Plain-language meaning | Precise technical meaning |
|------|------------------------|---------------------------|
| String | Text, written between quotes. | An immutable sequence of Unicode code points. |
| Index | The position of one character in text. | A zero-based offset into a string sequence. |
| Slice | A copied section of text. | A new string made from `text[start:stop:step]`. |
| f-string | A string that inserts values with braces. | A formatted string literal evaluated at runtime. |
| Unicode | A standard for representing the world's characters. | A coded character set with code points such as U+00E9. |
| Encoding | A rule for turning text into bytes. | A mapping such as UTF-8 from code points to byte sequences. |
| Byte | A binary data unit; text must be encoded into bytes. | One unit of binary data; text must be encoded to become bytes. |
| Mojibake | Garbled text after a wrong encoding choice. | The visible result of decoding bytes with an incompatible encoding. |

## 5. First-principles explanation

A Python `str` is a sequence of Unicode code points. `len(text)` counts those code points, and `text[0]` returns the first one. A slice such as `text[:4]` returns a new string; it does not modify the original because strings are immutable. This is why string operations are safe to share: a function cannot change a caller's string in place.

The visible character count is not the same as the byte count. To store or transmit text, Python encodes it. UTF-8 is the default for `str.encode()` and for files opened in text mode on modern Python. In UTF-8, plain ASCII letters use one byte, `é` uses two bytes, and the em dash `—` uses three bytes. `len(text)` counts code points; `len(text.encode("utf-8"))` counts bytes. Both numbers are useful, but they answer different questions.

An f-string evaluates expressions inside braces and formats them. `f"{currency} {whole}.{cents:02d}"` is easier to review than building the same result with several `+` operations, and the format specifier `02d` guarantees two digits. Concatenation also fails when one side is not a string, while an f-string converts the displayed value deliberately.

Escaping lets you include characters that would otherwise end the string or create a new line. `"\n"` is a newline, `"\t"` is a tab, and `"\""` is a quote inside a double-quoted string. A raw string such as `r"C:\data"` treats backslashes literally, which is useful for Windows paths but not for ordinary sentence text.

Unicode is not an advanced optional topic. Names, currencies and addresses are part of ordinary finance data. The beginner rule is: keep text as text, slice text by characters, encode only at a boundary such as a file or network call, and choose UTF-8 explicitly when you encode or decode.

## 6. Visual model

```
text:       C  a  f  é     —     n  o  t  e  b  o  o  k
index:      0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
len(text):  15 code points
UTF-8:      C  a  f [é:2] [—:3] n o t e b o o k
len(bytes): 18 bytes
```

The index counts characters, not bytes. A three-byte em dash occupies one index position but three byte positions.

## 7. Small example

Create `starter/text_demo.py` and run it.

```python
description = "Café — notebook"
print(len(description))
print(description[:4])
print(description.encode("utf-8"))
print(len(description.encode("utf-8")))
print(f"Item: {description[:4]} | bytes: {len(description.encode('utf-8'))}")
```

Expected output:

```text
15
Café
b'Caf\xc3\xa9 \xe2\x80\x94 notebook'
18
Item: Café | bytes: 18
```

The `b'...'` prefix means bytes. `\xc3\xa9` is the UTF-8 encoding of `é`; it is not two visible characters. The final f-string shows how to keep the text readable while reporting the encoded size.

## 8. Five-hour learning plan

| Time | Activity | What you produce |
|------|----------|------------------|
| 45 minutes | Read the problem, explanation and vocabulary; run the small example. | A text-versus-bytes table for three strings. |
| 90 minutes | Guided implementation of `clean_description`, `truncate`, `format_receipt` and `describe_bytes`. | A working `text_tools.py`. |
| 75 minutes | Independent challenge: safe truncation and multilingual receipt labels. | A revised function and an acceptance-criteria check. |
| 45 minutes | Testing and debugging: ASCII, accents, emoji, escapes and boundary lengths. | A test log with observed output. |
| 30 minutes | Notes and active recall without looking at the code. | Answers to the recall prompts. |
| 15 minutes | Git checkpoint. | A reviewable commit. |

## 9. Guided implementation

1. Create `starter/text_tools.py`. Implement `clean_description(text)` so it rejects non-strings with `TypeError`, rejects empty or whitespace-only text with `ValueError`, and collapses repeated whitespace to one space.
2. Implement `truncate(text, limit)` using character slices. Reject a negative limit. If the text fits, return it unchanged; otherwise return the first `limit` characters with `...` appended. Explain why slicing bytes would be unsafe for multibyte characters.
3. Implement `format_receipt(description, amount_cents, currency="USD")`. Validate that `amount_cents` is an `int` but not a `bool`, and that it is not negative. Build the amount with integer arithmetic and an f-string. Add a test for `1250` and one for `0`.
4. Implement `describe_bytes(text)` returning `(character_count, byte_count, encoded_bytes)`. Use UTF-8 explicitly.
5. Run the tests and the demo. Compare the character count and byte count for `"Café"`, `"Coffee"` and `"Café 😀"`.

```bash
python book/stage-a-foundations/m03-python-engineering/day-022/starter/text_demo.py
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-022/tests -v
```

The tests import the completed module from `solution/`.

## 10. Independent challenge

Add a receipt label for a long description. The label must keep the first `limit` characters, append `...` only when text was removed, and never split a newline escape or produce a trailing space before the ellipsis. Then explain why `len(label)` can differ from `len(label.encode("utf-8"))`.

**Acceptance criteria**

- `truncate("Café notebook", 4)` returns `"Café..."` without breaking `é`.
- Text exactly at the limit is returned without `...`.
- A newline inside the text is preserved as a real line break, not shown as the two characters `\` and `n`.
- `describe_bytes("Café 😀")` reports a byte count greater than the character count.
- A short note explains the difference between a character and an encoded byte.

Attempt the task before opening the solution. A copied solution does not demonstrate the ability to diagnose encoding errors.

## 11. Testing and debugging

| Case type | Input | Expected result |
|-----------|-------|-----------------|
| Normal | `"Coffee"` | clean text, ASCII byte count equals character count |
| Normal | `"Café"` | accented text preserved; byte count is larger |
| Invalid | `""` and `"   "` | rejected as empty |
| Invalid | `None` or `123` | `TypeError` from the text boundary |
| Boundary | text exactly at the truncation limit | no ellipsis |
| Boundary | one character beyond the limit | ellipsis appears once |
| Unicode | `"Café 😀"` | no `UnicodeEncodeError` with UTF-8 |

Debugging routine:

1. Reproduce the problem with the shortest string that fails.
2. Print `repr(text)`, `len(text)`, `text.encode("utf-8")` and its length.
3. Compare a text slice with a byte slice.
4. State a hypothesis about which representation you sliced.
5. Change one encoding or slicing operation.
6. Re-run the normal, invalid, boundary and Unicode cases.
7. Add the failing string as a regression test.

A `UnicodeDecodeError` means bytes were decoded with the wrong encoding or the bytes are not valid for that encoding. Inspect the bytes first; do not add `errors="ignore"` to hide the problem.

## 12. Common mistakes

| Symptom | Cause | Diagnosis | Fix |
|---------|-------|-----------|-----|
| `Café` becomes `Caf` or shows a broken character. | A byte slice cut a multibyte character. | Compare `text[:4]` with `text.encode("utf-8")[:4]`. | Slice the `str`, not the encoded bytes. |
| A receipt shows `$ 12.5` instead of `$ 12.50`. | String formatting did not use a two-digit format. | Print the raw amount and the formatted result. | Use integer cents and `{cents:02d}`. |
| `UnicodeDecodeError` appears when reading a file. | The file was decoded with the wrong encoding. | Print the first bytes and the declared encoding. | Decode with the correct encoding; use UTF-8 at the boundary. |
| A newline appears as `\n` in the output. | The text contains escaped characters or was printed with `repr()`. | Compare `print(text)` with `print(repr(text))`. | Print the string normally; use `repr()` only for inspection. |
| Text length and storage size disagree. | Character count and byte count are different measures. | Print `len(text)` and `len(text.encode("utf-8"))`. | State which measure you need and label it. |

## 13. Retrieval and explain-back

Answer without looking at the code:

1. What does a string index count, and how is that different from UTF-8 bytes?
2. Why does an f-string make formatting easier to read than concatenation?
3. What causes a `UnicodeDecodeError` and what should you check first?
4. Why is a string immutable, and what does a slice return?
5. When is a raw string useful, and when can it mislead you?

Then explain to a partner why `text[:4]` is safer than `text.encode("utf-8")[:4]` for a receipt label.

## 14. Completion criteria

- [ ] I can index and slice a string without breaking a Unicode character.
- [ ] I can format an integer cent amount with an f-string.
- [ ] I can explain text, code points, UTF-8 bytes and mojibake.
- [ ] I tested normal, invalid, boundary and multilingual cases.
- [ ] I completed the failure experiment and restored text-level slicing.
- [ ] I recorded the character and byte counts for at least three strings.
- [ ] I committed the module and the test log.

## 15. Assessment evidence

Observable evidence for A-003:

- A receipt for an English description and a multilingual description.
- A text-versus-bytes table that shows character count, byte count and encoded bytes.
- A passing test run covering ASCII, accented text, emoji, escaped newline, empty text and the truncation boundary.

**Pass rule:** the receipt output is correct, the Unicode cases pass without `errors="ignore"`, and the learner can explain the difference between a character and a byte. A visually correct receipt with an unexplained encoding shortcut does not pass.

## 16. Project connection

P-001 transaction notes come from real people and real banks. A description may contain accents, emoji, currency symbols or a newline. This lesson makes those descriptions safe to format and display while keeping the underlying text exact. The work contributes to **P-001:M-02 — Validated, tested, packaged Python module** and prepares the text handling that DAY-023 will store in a list of transactions.

## 17. References and verification

| Official resource | Version/date checked | Claim/procedure supported |
|-------------------|----------------------|---------------------------|
| [Python text sequence types](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str) | Python 3.13.7, checked 2026-12-16 | Indexing, slicing, immutability and string methods. |
| [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html) | Python 3.13.7, checked 2026-12-16 | Code points, UTF-8, encoding and decoding errors. |
| [Formatted string literals](https://docs.python.org/3/reference/lexical_analysis.html#f-strings) | Python 3.13.7, checked 2026-12-16 | f-string expressions and format specifiers. |
| [Python tutorial: input and output](https://docs.python.org/3/tutorial/inputoutput.html) | Python 3.13.7, checked 2026-12-16 | Formatting output and working with files. |

Examples were executed with Python 3.13.7. The byte counts assume UTF-8, which is the default used in the examples.

## 18. Transfer to the Next Build

- **Build context:** P-001 - Foundations and problem understanding stage; module M03; milestone P-001:M-02.
- **Project application:** Makes P-001 transaction descriptions and receipt lines readable and safe for names beyond plain ASCII.
- **Transfer from:** Prior build: DAY-021 (typed values become text).
- **Transfer to:** DAY-081 - Internationalization: Unicode and locale formats.
- **Recall prompts:** What does a string index count, and how is that different from UTF-8 bytes? Why does an f-string make formatting easier to read than concatenation? What causes a UnicodeDecodeError and what should you check first?
- **Integration checkpoint:** Commit text_tools.py and the receipt examples; DAY-023 collects the formatted descriptions in a list.
- **Failure experiment:** Slice an encoded byte string instead of the text, decode with the wrong encoding, and explain the mojibake or UnicodeDecodeError before restoring text-level slicing.

The next build stores these formatted descriptions in a collection, and the later internationalization lesson revisits locale-aware formatting at greater depth.

## 19. Git checkpoint

```bash
git add book/stage-a-foundations/m03-python-engineering/day-022 labs/lab-022
git commit -m "learn: complete DAY-022 strings Unicode and formatting"
```

Include the receipt examples and the text-versus-bytes table. The complete implementation is in `solution/text_tools.py`; do not put it in the learner-facing starter.
