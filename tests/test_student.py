import os
import tempfile
import unittest
from unittest.mock import patch
from student import record, profile, strategy

class StudentTest(unittest.TestCase):
    def test_evidence_and_adaptation(self):
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ,{"MENTOR_DB":d+"/test.db"}):
            record("a","loops","test",{"passed":0,"total":3})
            record("a","loops","hint",{"misconception":"accumulator"})
            record("a","loops","test",{"passed":3,"total":3})
            s=profile("a")["loops"]
            self.assertEqual(s["gain"],1)
            self.assertEqual(s["attempts"],2)
            self.assertEqual(s["hints"],1)
            self.assertEqual(s["independent_passes"],0)
            self.assertEqual(s["gaps"],["accumulator"])
            self.assertEqual(strategy(s,s["last_execution"]),"reflection")
            self.assertEqual(profile("b"),{})
    def test_debugging_and_scaffold(self):
        self.assertEqual(strategy({},{"exit_code":1}),"debugging_question")
        self.assertEqual(strategy({"hints":2},{"exit_code":1}),"targeted_scaffold")
