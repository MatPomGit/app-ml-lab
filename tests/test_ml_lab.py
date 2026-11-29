import sys
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ml_lab import run


class RunnerTests(unittest.TestCase):
    def test_exit_status(self):
        self.assertEqual(run({"command": [sys.executable, "-c", "raise SystemExit(7)"]}), 7)

    def test_reject_shell_string(self):
        with self.assertRaises(ValueError):
            run({"command": "echo hello"})

    @patch("ml_lab.subprocess.run")
    def test_ssh(self, mock):
        mock.return_value.returncode = 0
        self.assertEqual(run({"command": ["python", "a b.py"], "host": "user@host"}), 0)
        self.assertEqual(mock.call_args.args[0],
                         ["ssh", "-o", "BatchMode=yes", "--", "user@host", "python 'a b.py'"])

    def test_invalid_host(self):
        with self.assertRaises(ValueError):
            run({"command": ["echo"], "host": "-oProxyCommand=bad"})
