[Overview](../README.md) / API reference

# Python and CLI

## `kaplo.critical_thinking(argument: str) -> str`

Pass one Python string. Empty strings, embedded NULs and multilingual text are supported. No normalization, truncation or tokenization is applied. Non-string arguments fall outside the contract. Type hints are advisory.

Each call returns exactly one of `נהוראי` and `מפגינים אנרכיסטים`. Calls share Python's default pseudorandom generator. Repeating a question may change the answer. No input is persisted by the engine.

## `kaplo [--json] [argument]`

The installed command and `python -m kaplo` have identical behavior.

| Invocation | Behavior |
| --- | --- |
| `kaplo "text"` | Print one label and a newline |
| `kaplo ""` | Evaluate an empty string |
| `kaplo -- "-1"` | Accept a leading hyphen |
| `kaplo --json < essay.txt` | Read stdin through EOF as one submission |
| `kaplo --version` | Print installed version |
| `kaplo --help` | Print usage |

Explicit text takes precedence over stdin. With no argument and an interactive terminal, the CLI prints usage and exits with status 2. Successful calls exit with 0. Use a UTF-8 terminal for Hebrew.

### JSON schema

| Field | Type | Meaning |
| --- | --- | --- |
| `label` | string | Selected Hebrew response |
| `code_points` | integer | Length of the decoded Python string, including any trailing newline |

A piped document is fully buffered. The engine's constant auxiliary space bound excludes that buffer. Interactive shell history can retain command-line arguments.
