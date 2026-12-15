# dejet

dejet grew out of a script I kept copying between projects to handle row histogram in SQL statements.

dejet: compact sql utility for row histogram (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: string literals may contain semicolons, and a trailing semicolon is optional in some clients and required in others.

## Usage

```sh
python -m dejet input.sql
```

Or from code:

```python
from main import run

status = run(["--report", "data.sql"])
print(status)
```

Exit status is 0 when every statement passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Comments can hide parts of a statement from naive splitters.
- NULL comparisons need IS NULL, not =.
- Keywords are case-insensitive but identifiers may not be.

## Install

```sh
pip install git+https://github.com/fehoz/dejet
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
| `--strict` | fail on the first problem instead of collecting all of them |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

String literals may contain semicolons. A trailing semicolon is optional in some clients and required in others. Comments can hide parts of a statement from naive splitters. NULL comparisons need IS NULL, not =. Keywords are case-insensitive but identifiers may not be. Identifier quoting differs between dialects (double quotes, backticks, brackets).

## Example report

```
dejet: statement 1: ok - string literals may contain semicolons
dejet: statement 2: fix - a trailing semicolon is optional in some clients and require
dejet: statement 3: warn - comments can hide parts of a statement from naive splitters
dejet: statement 4: fix - NULL comparisons need IS NULL, not =
dejet: statement 5: fix - keywords are case-insensitive but identifiers may not be
dejet: statement 6: ok - identifier quoting differs between dialects (double quotes, 
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Errors go to stderr and findings to stdout. Findings are sorted so output is stable. Defaults are strict; flags relax them.

## Changelog

- unreleased: initial version.
