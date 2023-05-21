# Configuration Guide

The defaults in `config/defaults.json` keep the CLI behavior predictable:

- `prompt_count` controls how many questions the CLI rotates during `new` sessions.
- `default_tags` offers a starting tag list that pairs well with weekend reflections.
- `log_folder` can be customized if you want to stash entries somewhere other than `logs`.

You can copy the JSON file into `config/local.json` and tweak values before running the CLI. The codebase intentionally keeps everything in plain JSON so referencing it from another script is straightforward.
