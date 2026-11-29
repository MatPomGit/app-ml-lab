import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ml_lab import run


class RunnerTests(unittest.TestCase):
    def test_exit_status(self):
        self.assertEqual(run({"command": [sys.executable, "-c", "raise SystemExit(7)"]}), 7)

    def test_reject_shell_string(self):
        with self.assertRaises(ValueError):
            run({"command": "echo hello"})
