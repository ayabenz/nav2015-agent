import unittest
from scripts.autonomous.orchestrator import select, transition

class OrchestratorTests(unittest.TestCase):
    def test_select(self):
        state = {"branch": "feature/incremental-source-depth-tracing",
                 "stages": {k: {"status": "passed" if k in "ABC" else "pending"} for k in "ABCDEF"}}
        self.assertEqual(select(state), "D")
        state["branch"] = "datascrip"
        with self.assertRaises(ValueError):
            select(state)

    def test_retry(self):
        state = {}
        for i in range(5):
            transition(state, "D", False, i)
        self.assertEqual(state["status"], "blocked")
        with self.assertRaises(ValueError):
            transition(state, "D", False, 6)

    def test_budget(self):
        state = {"iterations": 29}
        transition(state, "D", True, 1)
        self.assertEqual(state["status"], "blocked")
