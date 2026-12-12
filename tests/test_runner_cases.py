import unittest
from runner import CASES
from mentor import EXERCISES

class RunnerCasesTest(unittest.TestCase):
    def test_every_exercise_has_cases(self):
        self.assertEqual(set(CASES), set(EXERCISES))
        for name, cases in CASES.values():
            self.assertTrue(name.isidentifier())
            self.assertGreaterEqual(len(cases), 3)
