import unittest
from mentor import inspect_code, demo_feedback

class MentorTests(unittest.TestCase):
    def test_syntax(self):
        self.assertIsNotNone(inspect_code("for x in range(2)"))
        self.assertIsNone(inspect_code("print(1)"))
    def test_progression(self):
        self.assertNotEqual(demo_feedback("loops","pass",1)["response"],demo_feedback("loops","pass",2)["response"])
    def test_syntax_priority(self):
        self.assertEqual(demo_feedback("loops","def",1)["strategy"],"syntax_question")
