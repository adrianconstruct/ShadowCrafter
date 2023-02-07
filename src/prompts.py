"""Logic around the rotating prompt bank for quick entries."""
from random import sample
from typing import List

PROMPT_POOL: List[str] = [
    "What small win from today deserves a note?",
    "Name one unexpected thing you noticed this week.",
    "How did a challenge change your perspective?",
    "What idea is simmering in the background today?",
    "Tell the short version of a conversation that stuck with you.",
    "What habit felt different to practice lately?",
    "What future you are trying to care for tonight?",
    "Describe a micro-task that felt satisfying to finish.",
]


def pick_prompts(count: int = 2) -> List[str]:
    """Return a random sample of prompts for a session."""
    if count <= 0:
        return []
    return sample(PROMPT_POOL, min(count, len(PROMPT_POOL)))
