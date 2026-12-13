# Separate parsing from your import contract

## 1. Preserve input before interpreting it

Open text CSV with `newline=''` so csv handles quoted embedded newlines.
Choose the delimiter explicitly. Use `utf-8-sig` when your input contract permits
a BOM; do not silently assume every file uses that encoding. Python csv returns
strings: retain identifiers such as 007 until your own schema says otherwise.

## 2. Validate before dictionary mapping

`import_contract.load` first parses rows, then checks header uniqueness and
widths. This avoids duplicate keys silently overwriting values during mapping.
Strict parsing alone will not reject short rows. Blank records are rejected
here, not silently skipped; choose and test your own rule.

Run this local integration recipe from the repository root:

```python
from import_contract import load
rows = load('fixtures/bom-unicode.csv', encoding='utf-8-sig')
records = [dict(zip(rows[0], row)) for row in rows[1:]]
assert records == [{'item': 'cedar', 'note': 'café 🌿'}]
```

## 3. Exercise your existing importer

Copy the cases you need into your test resources under the included permission.
In `test_expected_outcomes`, replace `load` with a small adapter for your importer:
return list-of-list strings, or translate your documented validation failures to
the expected codes. Do not translate arbitrary failures into a passing result.
If your policy differs, change the expected outcome with a written reason rather
than implying your parser is broken. Keep a baseline copy to show what changed.

For CI that already has Python, run `python3 -B -m unittest -v` in this directory.
No package manager, GitHub Actions workflow, external service or paid runner is
required. CI setup/cost decisions remain yours.

## 4. See the failure these checks prevent

```python
import csv
from io import StringIO
rows = list(csv.reader(StringIO('item,item\ncedar,sprout\n')))
assert dict(zip(rows[0], rows[1])) == {'item': 'sprout'}  # first value lost
```

Our duplicate-header fixture rejects this before mapping. Likewise, a plain
`splitlines()` destroys embedded CRLF field contents, and automatic integer
conversion destroys leading zeros. Add regression cases for your own policies;
use synthetic labels only.
