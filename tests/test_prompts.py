"""Tiny test suite for prompt helpers."""
import unittest

from src.prompts import PROMPT_POOL, pick_prompts


class PromptTests(unittest.TestCase):

    def test_pick_prompts_count_respected(self):
        selected = pick_prompts(2)
        self.assertEqual(len(selected), 2)

    def test_pick_prompts_unique_when_possible(self):
        selected = pick_prompts(len(PROMPT_POOL))
        self.assertEqual(set(selected), set(PROMPT_POOL))

    def test_pick_prompts_zero(self):
        self.assertEqual(pick_prompts(0), [])


if __name__ == "__main__":
    unittest.main()
