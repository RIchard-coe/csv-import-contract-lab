# Why CSV-to-dictionary conversion can hide malformed rows

A successful parse is not the same as a lossless import. Before mapping CSV
rows to dictionaries, decide what duplicate names and uneven widths mean.
These synthetic examples run with Python's standard library; no new parser
or dependency is needed.

## Duplicate headers overwrite values

    >>> import csv
    >>> from io import StringIO
    >>> source = 'item,item\ncedar,sprout\n'
    >>> list(csv.DictReader(StringIO(source)))
    [{'item': 'sprout'}]

The first value is no longer represented. This is not evidence that CSV parsing
failed: dictionary keys cannot represent two separate columns with the same name.
Our example contract rejects exact duplicate names before mapping. An alternative
is to preserve positional rows and separately label columns. Renaming duplicates
is also a policy, but document the rule and preserve the original header.

## Extra and missing fields have different outcomes

    >>> list(csv.DictReader(StringIO('item,note\ncedar,green,extra\n')))
    [{'item': 'cedar', 'note': 'green', None: ['extra']}]
    >>> list(csv.DictReader(StringIO('item,note\ncedar\n')))
    [{'item': 'cedar', 'note': None}]
    >>> list(csv.DictReader(StringIO('item,note\ncedar,\n')))
    [{'item': 'cedar', 'note': ''}]

An extra-field list under the default `None` key is easy to ignore downstream.
A missing field becomes `None`; an explicitly empty field remains an empty string.
These defaults may be useful, but silently discarding the extra-field key or
coalescing both missing and empty values can erase distinctions you need.

## Validate first, then map

With this lab's policy, `load` rejects duplicate headers and width mismatches.
Only map after that check succeeds:

    >>> from import_contract import load, ImportRejected
    >>> rows = load('fixtures/bom-unicode.csv', encoding='utf-8-sig')
    >>> [dict(zip(rows[0], row)) for row in rows[1:]]
    [{'item': 'cedar', 'note': 'café 🌿'}]
    >>> load('fixtures/duplicate-header.csv')
    Traceback (most recent call last):
        ...
    import_contract.ImportRejected: duplicate_header
    >>> load('fixtures/extra-field.csv')
    Traceback (most recent call last):
        ...
    import_contract.ImportRejected: row_width:2
    >>> load('fixtures/short-row.csv')
    Traceback (most recent call last):
        ...
    import_contract.ImportRejected: row_width:2

Run these examples from the repository root:

```sh
python3 -B -m doctest -v DICT-MAPPING.md
python3 -B -m unittest -v
```

This is a deliberately narrow policy, not universal CSV validity or production
certification. It does not trim names, normalize case, enforce required columns,
convert types, limit file size, or validate spreadsheet safety. A header-only
file is accepted and maps to no records. Add domain rules explicitly rather than
mistaking successful dictionary conversion for validation.

See [the integration tutorial](TUTORIAL.md) and the fixture oracle `cases.json`.
Python's [DictReader documentation](https://docs.python.org/3/library/csv.html#csv.DictReader)
describes `restkey` and `restval` for customizing uneven-row handling.

If your importer uses a different policy, share a tiny synthetic example in this
repository's issues, along with the expected result. Never post customer data.

## Visual summary

![CSV with duplicate item headers maps cedar and sprout to a dictionary containing only sprout. Validate unique headers before dictionary mapping, or preserve positional columns.](media/csv-duplicate-header.png)

[Editable SVG source](media/csv-duplicate-header.svg). Original educational graphic; synthetic example, no customer data.
