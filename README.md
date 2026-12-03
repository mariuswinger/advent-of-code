# Advent of Code

Here are my solutions for AoC.

## Setup

Tools are managed with [mise](https://mise.jdx.dev) and dependencies with [uv](https://docs.astral.sh/uv/):

```sh
mise install
uv sync
```

Secrets go in `mise.local.toml` (git-ignored):

```toml
[env]
AOC_SESSION_TOKEN = "<session cookie from adventofcode.com>"
ENCRYPTION_KEY = "<Fernet key used to encrypt/decrypt input files>"
```

Puzzle inputs are committed only as `input.txt.ENCRYPTED`. The plain `input.txt` is git-ignored and recreated from the encrypted file when needed.

## Usage

All tasks take the year and day as positional arguments. Run `mise run <task> --help` for details.

| Task | Example | Description |
|---|---|---|
| `init` | `mise run init 2026 4` | Create the day's directory from the template and download (and encrypt) the input |
| `solve` | `mise run solve 2026 4 a` | Print the answer for a part (`a` or `b`). `--input-file test.txt` uses another input file |
| `submit` | `mise run submit 2026 4 a` | Compute the answer and submit it to AoC |
| `profile` | `mise run profile 2026 4` | Time both parts. Options: `--run-count`, `--cut-off-time`, `-o/--output`, `-f/--force-rerun` |

## 2024
Used the trusty Python. Also made a quick little CLI to wrap around the solutions.

## 2023
Tried using Golang to familiarize with the language. Dropped off quickly.
