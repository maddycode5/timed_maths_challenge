import io
import unittest
from unittest.mock import patch

import timed_math_challenge as tmc


class TestTimedMathChallenge(unittest.TestCase):
    def test_generate_problem_valid_expression_and_answer(self):
        for _ in range(50):
            exp, answer = tmc.generate_problem()
            parts = exp.split()
            self.assertEqual(len(parts), 3)
            left, op, right = int(parts[0]), parts[1], int(parts[2])
            self.assertGreaterEqual(left, tmc.MIN_OPERAND)
            self.assertLessEqual(left, tmc.MAX_OPERAND)
            self.assertGreaterEqual(right, tmc.MIN_OPERAND)
            self.assertLessEqual(right, tmc.MAX_OPERAND)
            self.assertIn(op, tmc.OPERATORS)
            self.assertEqual(answer, tmc.OPERATORS[op](left, right))

    def test_get_problem_count_strips_whitespace_and_rejects_invalid(self):
        inputs = ["abc", "7", " 5 "]
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new_callable=io.StringIO) as out:
            count = tmc.get_problem_count()
        self.assertEqual(count, 5)
        self.assertIn("Please enter a valid number", out.getvalue())
        self.assertIn("Please choose a valid number", out.getvalue())

    def test_main_reports_wrong_attempts_and_accuracy(self):
        problems = [("2 + 3", 5), ("4 * 5", 20)]
        # count=2, enter to start, wrong guess, non-numeric, right guess with spaces, right guess
        inputs = ["5", "", "4", "abc", " 5 ", "20"]
        with (
            patch("timed_math_challenge.TOTAL_PROBLEMS", [5]),
            patch("timed_math_challenge.generate_problem", side_effect=[("2 + 3", 5), ("4 * 5", 20), ("1 + 1", 2), ("2 + 2", 4), ("3 + 3", 6)]),
            patch("builtins.input", side_effect=["5", "", "4", "abc", " 5 ", "20", "2", "4", "6"]),
            patch("sys.stdout", new_callable=io.StringIO) as out,
        ):
            tmc.main()

        output = out.getvalue()
        self.assertIn("Incorrect, try again!", output)
        self.assertIn("Please enter a valid integer", output)
        self.assertIn("with 1 wrong attempt(s)", output)
        self.assertIn("83.3% accuracy", output)

    def test_main_quit_gracefully(self):
        with (
            patch("timed_math_challenge.TOTAL_PROBLEMS", [5]),
            patch("timed_math_challenge.generate_problem", return_value=("2 + 3", 5)),
            patch("builtins.input", side_effect=["5", "", "q"]),
            patch("sys.stdout", new_callable=io.StringIO) as out,
        ):
            tmc.main()

        self.assertIn("Challenge ended early.", out.getvalue())


if __name__ == "__main__":
    unittest.main()
