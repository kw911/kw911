# Command Reference

| Command | Description |
| ------- | ----------- |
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

Every command that reads a file also accepts piped stdin when the file
argument is omitted.

## Examples

```bash
devkit csv2md samples/example.csv --align center
devkit textstats README.md
devkit jsonfmt data.json --sort-keys --minify
devkit dedupe notes.txt --keep-last
devkit hashfile samples/example.csv --algo sha256
devkit slugify "Hello, World!"
devkit wordwrap README.md --width 72
echo -n "hello" | devkit base64
devkit base64 --decode encoded.txt
devkit uuid --count 3 --upper
devkit json2csv examples/users.json
devkit csv2json examples/people.csv
```
