import unittest
from pytrace.checker import analyze

class CheckerTests(unittest.TestCase):
    def test_print(self):
        self.assertEqual(analyze("print('debug')")[0].code, "PT001")
    def test_bare_except(self):
        self.assertEqual(analyze("try:\n    pass\nexcept:\n    pass")[0].code, "PT002")
    def test_mutable_default(self):
        self.assertEqual(analyze("def f(items=[]):\n    return items")[0].code, "PT003")
    def test_clean_source(self):
        self.assertEqual(analyze("def add(a, b):\n    return a + b"), [])
    def test_syntax_error(self):
        self.assertEqual(analyze("def broken(")[0].code, "PT000")

if __name__ == "__main__":
    unittest.main()
