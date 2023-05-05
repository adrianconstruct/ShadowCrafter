"""Helper to list the prompt pool for quick inspection."""
from src.prompts import PROMPT_POOL


def main() -> None:
    for idx, prompt in enumerate(PROMPT_POOL, start=1):
        print(f"{idx}. {prompt}")


if __name__ == "__main__":
    main()
