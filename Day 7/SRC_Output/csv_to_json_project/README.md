# csv_to_json

Converts a CSV file of student scores into a clean JSON file.
Rows that fail validation are logged as warnings and skipped.

## Input format
A CSV file with the columns `id`, `name`, `score`.

| Field | Rule |
|---|---|
| id | whole number |
| name | not empty |
| score | whole number from 0 to 100 |

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage
```bash
python -m csv_to_json --input data/students.csv --output output/students.json
```

Options:
- `--strict`      stop at the first invalid row
- `--log-level`   DEBUG, INFO, WARNING or ERROR (default INFO)

Exit codes: `0` success, `1` conversion failed (for example, missing input file).

## Project layout
- `errors.py` custom exceptions
- `validation.py` header and row rules
- `io_utils.py` read CSV, write JSON
- `converter.py` main logic
- `cli.py` command-line interface and logging setup

## Example
Input rows with problems are skipped and reported:
```
WARNING | csv_to_json.converter | Skipping malformed row row=4 reason=missing value for 'name'
```
