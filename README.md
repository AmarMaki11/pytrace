# PyTrace

A dependency-free static checker for a few Python source patterns. It uses Python's AST and never executes the inspected file.

## Checks
- `PT001`: `print()` call (review whether it is leftover debugging output)
- `PT002`: bare `except:` clause
- `PT003`: list, dict, or set literal used as a function default
- `PT000`: syntax error

## Requirements
Python 3.10+

## Run
From this directory:
```bash
python -m pytrace.cli path/to/file.py
```
Exit code is `1` when findings exist and `0` when none are found.

## Test
```bash
python -m unittest discover -s tests -v
```

## Limitations
PyTrace is a small educational checker, not a replacement for Ruff, Pylint, mypy, Bandit, or a security audit. It does not prove that a program is correct or incorrect.
