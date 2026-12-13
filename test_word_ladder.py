import itertools
from collections import deque
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from word_ladder import DEMO_WORDS, shortest_ladder


class WordLadderTests(unittest.TestCase):
    def test_demo_is_shortest_and_repeatable(self):
        expected = ["hit", "lit", "lot", "log", "cog"]
        self.assertEqual(shortest_ladder(" HIT ", "COG", DEMO_WORDS), expected)
        self.assertEqual(shortest_ladder("hit", "cog", reversed(sorted(DEMO_WORDS))), expected)

    def test_start_does_not_need_to_be_in_dictionary(self):
        self.assertEqual(shortest_ladder("cat", "cot", [" COT ", "cot", "co*"]), ["cat", "cot"])

    def test_same_word_takes_zero_moves(self):
        self.assertEqual(shortest_ladder("cat", "CAT", []), ["cat"])

    def test_missing_or_disconnected_target(self):
        self.assertIsNone(shortest_ladder("cat", "dog", ["cot", "dot"]))
        self.assertIsNone(shortest_ladder("cat", "dog", ["cat", "dog"]))

    def test_invalid_arguments(self):
        for start, goal in [("cat", "dogs"), ("c*t", "cat"), ("", "cat")]:
            with self.subTest(start=start, goal=goal), self.assertRaises(ValueError):
                shortest_ladder(start, goal, DEMO_WORDS)

    def test_matches_pairwise_reference_on_all_small_dictionaries(self):
        words = ["".join(item) for item in itertools.product("ab", repeat=3)]

        def reference(start, target, dictionary):
            queue = deque([(start, 0)])
            seen = {start}
            while queue:
                word, distance = queue.popleft()
                if word == target:
                    return distance
                for neighbor in dictionary - seen:
                    if sum(a != b for a, b in zip(word, neighbor)) == 1:
                        seen.add(neighbor)
                        queue.append((neighbor, distance + 1))
            return None

        for present in itertools.product((False, True), repeat=len(words)):
            dictionary = {word for word, keep in zip(words, present) if keep}
            for start, goal in itertools.product(words, repeat=2):
                result = shortest_ladder(start, goal, dictionary)
                distance = None if result is None else len(result) - 1
                self.assertEqual(distance, reference(start, goal, dictionary))
                if result:
                    self.assertEqual((result[0], result[-1]), (start, goal))
                    self.assertTrue(set(result[1:]) <= dictionary)
                    for left, right in zip(result, result[1:]):
                        self.assertEqual(sum(a != b for a, b in zip(left, right)), 1)


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(Path(__file__).with_name("word_ladder.py")), *args],
            capture_output=True,
            text=True,
        )

    def test_demo(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.splitlines(), ["hit -> lit -> lot -> log -> cog", "Changes: 4"])

    def test_custom_word_list(self):
        with tempfile.TemporaryDirectory() as folder:
            words = Path(folder) / "words.txt"
            words.write_text("COT\nDOT\nDOG\n", encoding="utf-8-sig")
            result = self.run_cli("cat", "dog", "--words", str(words))
        self.assertEqual(result.returncode, 0)
        self.assertIn("cat -> cot -> dot -> dog", result.stdout)

    def test_no_solution_and_bad_input(self):
        self.assertEqual(self.run_cli("hit", "zzz").returncode, 1)
        result = self.run_cli("hit", "word")
        self.assertEqual(result.returncode, 2)
        self.assertIn("same length", result.stderr)


if __name__ == "__main__":
    unittest.main()
