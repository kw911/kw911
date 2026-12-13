# Hi, I'm Kai Wen 👋

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Version](https://img.shields.io/badge/version-0.2.0-green)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

`devkit` is a small, **dependency-free** toolbox of everyday developer
utilities — one CLI, eleven commands, Python standard library only,
cross-platform (Windows / macOS / Linux).

## Install

```bash
git clone https://github.com/kw911/kw911.git
cd kw911
pip install -e .
```

Run without installing: `python -m devkit <command>`.

## Commands

| Command | What it does |
| --- | --- |
| `csv2md` | Convert a CSV file into a GitHub-flavored Markdown table |
| `textstats` | Count lines, words, characters and unique words |
| `jsonfmt` | Pretty-print, sort keys, or minify JSON |
| `dedupe` | Remove duplicate lines while keeping order |
| `hashfile` | Compute a file digest (sha256 by default) |
| `slugify` | Turn text into a URL-friendly slug |
| `wordwrap` | Wrap text to a maximum width |
| `base64` | Base64-encode or decode text |
| `uuid` | Generate one or more UUIDs |
| `json2csv` | Convert a JSON array of objects into CSV |
| `csv2json` | Convert CSV into a JSON array of objects |

Full reference: [docs/COMMANDS.md](docs/COMMANDS.md).

## Quick examples

```text
$ devkit csv2md samples/example.csv --align center
| name | language | stars |
| :---: | :---: | :---: |
| kw911 | Python | 0 |
| csv2md | Markdown | 0 |
```

```bash
devkit slugify "Hello, World!"        # hello-world
devkit uuid --count 3 --upper
devkit json2csv examples/users.json
devkit csv2json examples/people.csv --indent 2
devkit hashfile README.md --algo sha256
```

Add `--help` after any command for its options.

## Design

- **Zero runtime dependencies** — pure Python standard library.
- **No network access** — every command is local and deterministic.
- **One module per command** in `devkit/`, wired by a single `cli.py`.
- **Tested** with a standard-library-only suite: `python tests/test_devkit.py`.

## Project layout

```text
devkit/            # package: one module per command + cli.py
tests/             # stdlib-only test suite
samples/ examples/ # sample inputs
docs/              # command reference
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Security issues: please read [SECURITY.md](SECURITY.md). Plans: [ROADMAP.md](ROADMAP.md).

## License

MIT © Kai Wen
