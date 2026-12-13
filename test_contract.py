import json
from pathlib import Path
import tempfile
import unittest
from generate import generate
from import_contract import load, ImportRejected

ROOT = Path(__file__).resolve().parent
CASES = json.loads((ROOT / 'cases.json').read_text(encoding='utf-8'))

class ContractTests(unittest.TestCase):
    def test_unique_names(self):
        self.assertEqual(len(CASES), len({c['name'] for c in CASES}))

    def test_generation_reproducible_and_committed_bytes(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder)
            generate(target)
            before = {p.name: p.read_bytes() for p in target.iterdir()}
            generate(target)
            self.assertEqual(before, {p.name: p.read_bytes() for p in target.iterdir()})
            self.assertEqual(set(before), {p.name for p in (ROOT / 'fixtures').glob('*.csv')})
            for name, data in before.items():
                self.assertEqual(data, (ROOT / 'fixtures' / name).read_bytes())

    def test_expected_outcomes(self):
        for case in CASES:
            with self.subTest(case=case['name']):
                path = ROOT / 'fixtures' / (case['name'] + '.csv')
                options = dict(encoding=case['encoding'], delimiter=case['delimiter'])
                if case['error']:
                    with self.assertRaises(ImportRejected) as caught:
                        load(path, **options)
                    self.assertEqual(str(caught.exception), case['error'])
                else:
                    self.assertEqual(load(path, **options), case['rows'])

    def test_no_formula_prefixes_in_expected_cells(self):
        for case in CASES:
            for row in case['rows'] or []:
                for cell in row:
                    self.assertFalse(cell.lstrip().startswith(('=', '+', '-', '@')))

if __name__ == '__main__':
    unittest.main()
