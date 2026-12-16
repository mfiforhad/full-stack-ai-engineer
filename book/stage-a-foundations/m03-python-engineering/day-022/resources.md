# DAY-022 resources

- [Python text sequence types](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str): indexing, slicing and common string methods.
- [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html): code points, UTF-8 and decoding errors.
- [Formatted string literals](https://docs.python.org/3/reference/lexical_analysis.html#f-strings): f-string expressions and format specs.
- [Python tutorial: input and output](https://docs.python.org/3/tutorial/inputoutput.html): formatted output and file text mode.

Checked with Python 3.13.7 on 2026-12-16.

```bash
python book/stage-a-foundations/m03-python-engineering/day-022/starter/text_demo.py
python -m unittest discover -s book/stage-a-foundations/m03-python-engineering/day-022/tests -v
python -m unittest discover -s labs/lab-022 -v
```

Use UTF-8 explicitly at file and network boundaries. Do not use `errors="ignore"` to hide a decoding defect.
