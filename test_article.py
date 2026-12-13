import doctest
from pathlib import Path
import unittest

class ArticleTests(unittest.TestCase):
    def test_dictionary_mapping_examples(self):
        failures, attempted = doctest.testfile(
            str(Path(__file__).with_name('DICT-MAPPING.md')),
            module_relative=False)
        self.assertGreaterEqual(attempted, 12)
        self.assertEqual(failures, 0)
