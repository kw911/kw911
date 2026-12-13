# Contributing

Thanks for your interest in `devkit`!

## Development setup

```bash
git clone https://github.com/kw911/kw911.git
cd kw911
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS / Linux: source .venv/bin/activate
pip install -e .
```

## Running tests

```bash
python tests/test_devkit.py
```

## Guidelines

- Keep everything **dependency-free** — standard library only.
- Add a test for every new command or behavior.
- Keep functions small and documented with docstrings.
- Open one focused pull request per change.
