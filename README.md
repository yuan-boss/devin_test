# devin_test

A small Python command-line program that prints a friendly greeting. It serves
as a minimal reference for script structure, argument parsing, and testing.

## Requirements

- Python 3.10+ (uses `X | None` type-hint syntax)

## Usage

```bash
# Default greeting
python hello.py
# -> Hello, World!

# Greet someone by name
python hello.py Richard
# -> Hello, Richard!

# Customize the greeting word
python hello.py Richard --greeting Hi
# -> Hi, Richard!
```

### Options

| Argument            | Description                          | Default |
| ------------------- | ------------------------------------ | ------- |
| `name`              | Name to greet (positional)           | `World` |
| `-g`, `--greeting`  | Greeting word to use                 | `Hello` |

## Development

Run the test suite with [pytest](https://docs.pytest.org/):

```bash
pip install pytest
pytest
```
