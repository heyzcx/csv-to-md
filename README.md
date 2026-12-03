# csv-to-md

Convert a CSV file to a Markdown table from the terminal — zero-dependency Python CLI.

## Install

No dependencies. Requires Python 3.8+.

```bash
git clone https://github.com/heyzcx/csv-to-md.git
cd csv-to-md
```

## Usage

```bash
# File to stdout
python csv_to_md.py data.csv

# From stdin
cat data.csv | python csv_to_md.py

# Write to a file, centered columns
python csv_to_md.py data.csv --output table.md --align center

# Custom delimiter, first row treated as data
python csv_to_md.py data.csv --delimiter ';' --no-header
```

## Options

| Option | Description |
| --- | --- |
| `input` | CSV file to read (default: stdin) |
| `-o, --output` | Write output to a file instead of stdout |
| `-d, --delimiter` | CSV field delimiter (default: `,`) |
| `--align` | Column alignment: `left`, `center`, `right` (default: `left`) |
| `--no-header` | Treat the first row as data, not a header |

## Example

Input (`sample.csv`):

```csv
Name,Age,City
Alice,30,New York
Bob,25,"San Francisco, CA"
```

Output:

```markdown
| Name | Age | City |
| :--- | :--- | :--- |
| Alice | 30 | New York |
| Bob | 25 | San Francisco, CA |
```

Cells containing `|` are escaped, and quoted fields with commas are handled correctly.
