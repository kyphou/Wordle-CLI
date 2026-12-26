# Wordle CLI

A command-line Wordle game written in Python.

## Features
- Picks a random 5-letter target word from `allowed_answers.txt`
- Validates guesses against `allowed_words.txt` (guesses of invalid words and of invalid lengths aren't counted)
- Color-coded feedback using ANSI escape codes (green = exact match, yellow = letter in word, but wrong spot)
- Handles duplicate letters

## How to Run

Run from the `Wordle` folder (so the game can find the word list `.txt` files):

```bash
py wordle_cli.py
```

*(On macOS/Linux, use `python3` instead of `py`.)*

## Running Tests

```bash
py -m unittest -v test_game.py
```

## Project Files
- `wordle_cli.py` — main game logic and CLI loop
- `test_game.py` — unit tests using `unittest`
- `allowed_answers.txt` — list of possible secret words
- `allowed_words.txt` — list of valid guesses