import json
import subprocess
import sys
import unittest

LABELS = {"נהוראי", "מפגינים אנרכיסטים"}


def invoke(*args, stdin=""):
    return subprocess.run(
        [sys.executable, "-X", "utf8", "-m", "kaplo", *args],
        input=stdin, capture_output=True, encoding="utf-8",
    )


class CommandTests(unittest.TestCase):
    def test_version(self):
        self.assertEqual(invoke("--version").stdout.strip(), "2.0.0")

    def test_plain_label(self):
        self.assertIn(invoke("מה דעתך?").stdout.strip(), LABELS)

    def test_empty_argument_has_priority(self):
        result = invoke("--json", "", stdin="ignored")
        self.assertEqual(json.loads(result.stdout)["code_points"], 0)

    def test_multiline_standard_input(self):
        text = "א\n🧠e\u0301\n"
        result = invoke("--json", stdin=text)
        self.assertEqual(result.returncode, 0, result.stderr)
        record = json.loads(result.stdout)
        self.assertEqual(set(record), {"label", "code_points"})
        self.assertIn(record["label"], LABELS)
        self.assertEqual(record["code_points"], len(text))

    def test_reject_extra_arguments(self):
        self.assertEqual(invoke("a", "b").returncode, 2)
