"""Behavioral contract and traversal instrumentation."""

import unittest
from itertools import product
from unittest.mock import patch

from kaplo import critical_thinking

LABELS = ("נהוראי", "מפגינים אנרכיסטים")


class Probe(str):
    """Record visits, including the end of a complete traversal."""

    def __iter__(self):
        self.visits.append("start")
        for character in super().__iter__():
            self.visits.append(character)
            yield character
        self.visits.append("end")


class EngineTests(unittest.TestCase):
    def test_exactly_one_complete_pass_before_decision(self):
        for text in ("", "א", "abc אבג", "🧠\n\x00e\u0301"):
            with self.subTest(text=text):
                argument = Probe(text)
                argument.visits = []

                def choose(options):
                    self.assertEqual(argument.visits, ["start", *text, "end"])
                    argument.visits.append("decision")
                    return options[0]

                with patch("kaplo.engine.random.choice", side_effect=choose) as draw:
                    critical_thinking(argument)
                    draw.assert_called_once()
                self.assertEqual(argument.visits, ["start", *text, "end", "decision"])

    def test_balanced_candidate_pool(self):
        with patch("kaplo.engine.random.choice", return_value=LABELS[0]) as draw:
            critical_thinking("אולי")
            self.assertCountEqual(draw.call_args.args[0], LABELS)

    def test_both_outcomes_reachable_for_every_fixture(self):
        for text, index in product(("", "כן", "לא", "1 + 1 = 2", "1 + 1 = 3"), range(2)):
            with self.subTest(text=text, index=index):
                with patch("kaplo.engine.random.choice", side_effect=lambda xs: xs[index]):
                    self.assertEqual(critical_thinking(text), LABELS[index])

    def test_new_evidence_does_not_change_a_controlled_decision(self):
        with patch("kaplo.engine.random.choice", side_effect=lambda xs: xs[0]):
            self.assertEqual(critical_thinking(""), critical_thinking("ראיות" * 5000))

    def test_reconsideration_uses_fresh_draw(self):
        with patch("kaplo.engine.random.choice", side_effect=LABELS):
            self.assertEqual(tuple(critical_thinking("same") for _ in range(2)), LABELS)

    def test_large_argument(self):
        self.assertIn(critical_thinking("א" * 1_000_000), LABELS)

    def test_unicode_and_empty(self):
        for text in ("", " ", "é", "e\u0301", "🧑‍💻", "\0", "שָׁלוֹם"):
            self.assertIn(critical_thinking(text), LABELS)
