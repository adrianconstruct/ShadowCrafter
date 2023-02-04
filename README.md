# LumenLog

LumenLog is a weekend solo project that sketches out a personal journaling CLI with guided micro-prompts and offline-friendly storage. The goal is to capture quick reflections, progress notes, and ideas without making the workflow feel like a chore.

## What It Does
- Spins up a short guided prompt cycle whenever the user wants to log something new.
- Stores each entry in a daily JSON file for easy manual inspection or future parsing.
- Keeps configuration and prompt templates in plain text so the experience stays transparent.

## Architecture
1. `src/lumenlog.py` orchestrates the CLI, takes user arguments, and prints friendly messages.
2. `src/prompts.py` contains the prompt pool and helper logic for picking varied questions.
3. `src/storage.py` abstracts how entries get saved to disk without a heavy database.
4. `config/` holds the default settings, while `docs/` lays out usage notes for later reference.

## Next Steps
- Add a prompt curl to the CLI for better randomness.
- Sketch some draft templates in `docs/` for sharing the tool with friends.
- Keep writing commits in small chunks so the repo feels like a real-lived project.
