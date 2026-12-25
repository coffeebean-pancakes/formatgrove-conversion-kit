import unittest
import tempfile
from pathlib import Path
from check import compare, normalized, FIXTURES


class KitTests(unittest.TestCase):
    def test_cases(self):
        expected = list(FIXTURES.glob('*/expected.*'))
        self.assertEqual(len(expected), 8)
        for path in expected:
            self.assertTrue(compare(path, path))
            self.assertEqual(len(list(path.parent.glob('input.*'))), 1)

    def test_csv(self):
        data = b'id,note\r\n001,"a,b"\r\n002,"c\nd"'
        self.assertEqual(normalized(data, '.csv')[1:], [['001','a,b'], ['002','c\nd']])

    def test_json_types(self):
        self.assertNotEqual(normalized(b'true', '.json'), normalized(b'1', '.json'))
        self.assertNotEqual(normalized(b'"001"', '.json'), normalized(b'1', '.json'))
        with self.assertRaises(ValueError):
            normalized(b'{"a":1,"a":2}', '.json')

    def test_comparison_modes(self):
        with tempfile.TemporaryDirectory() as d:
            actual = Path(d) / 'result.json'
            expected = FIXTURES / 'json-formatter' / 'expected.json'
            actual.write_bytes((expected.parent / 'input.json').read_bytes())
            self.assertTrue(compare(expected, actual))
            self.assertFalse(compare(expected, actual, exact=True))
            actual.write_bytes(b'{}')
            self.assertFalse(compare(expected, actual))


if __name__ == '__main__':
    unittest.main()
