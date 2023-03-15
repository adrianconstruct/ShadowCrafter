# Usage Notes

LumenLog is intentionally minimal. Invoke the script via `python -m lumenlog` once the environment is ready.

## Commands
- `new`: ask for a new entry and append it to a daily JSON file inside the `logs` folder. The CLI pulls two small prompts each time to keep the memoir short.
- `review`: print every entry recorded for a specific ISO date (defaulting to today). Use `--date` when you want to look back at another day.

## Workflow
1. Pick a prompt session when the daily energy drops.
2. Run `python -m lumenlog new --entry "Reflections go here" --tag dusk --tag stretch` to capture an entry.
3. Later, browse the journal with `python -m lumenlog review --date 2023-03-01`.
