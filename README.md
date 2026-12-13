# Hi, I'm Kai Wen 👋

[![CI](https://github.com/kw911/kw911/actions/workflows/ci.yml/badge.svg)](https://github.com/kw911/kw911/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

A small, **dependency-free** toolbox of everyday developer utilities, packaged as `devkit`.
Everything runs on the Python standard library alone — no third-party dependencies.

## Install

```bash
git clone https://github.com/kw911/kw911.git
cd kw911
pip install -e .
```

## Usage

```bash
devkit csv2md samples/example.csv --align center
devkit textstats README.md
devkit jsonfmt package.json --sort-keys
devkit dedupe notes.txt
devkit hashfile samples/example.csv --algo sha256
```

You can also run it without installing: `python -m devkit csv2md samples/example.csv`.

### Commands

| Command | What it does |
| --- | --- |
| `csv2md` | Convert a CSV file into a GitHub-flavored Markdown table |
| `textstats` | Count lines, words, characters and unique words |
| `jsonfmt` | Pretty-print, sort keys, or minify JSON |
| `dedupe` | Remove duplicate lines while keeping order |
| `hashfile` | Compute a file digest (sha256 by default) |

## Example

```text
$ devkit csv2md samples/example.csv --align center
| name | language | stars |
| :---: | :---: | :---: |
| kw911 | Python | 0 |
| csv2md | Markdown | 0 |
```

## Development

```bash
python tests/test_devkit.py     # run the test suite (stdlib only)
```

## License

MIT © Kai Wen
