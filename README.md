# sudoki-cli

## Description
A terminal-based Sudoku game built in Python. Generates a puzzle with a unique solution, lets you play move-by-move, and supports saving/loading your progress.

## Features

- Randomized puzzle generation (backtracking solver under the hood)
- Three difficulty levels: `easy`, `medium`, `hard`
- Move validation (row, column, and 3x3 box rules)
- Save and load game progress from a file
- Clean grid printout in the terminal

## How to Play

```bash
python sudoku.py
```

You'll be prompted to start a new game or load a saved one. Enter moves as:

```
row col num
```

For example, `4 6 9` places `9` in row 4, column 6.

Other commands while playing:
- `save` — save your current progress to a file
- `load` — load a previously saved game
- `quit` — exit the game

## Requirements

- Python 3.x (no external dependencies — standard library only)

## Project Structure

```
sudoku-project/
├── sudoku.py       # Main game logic and CLI
├── README.md
├── LICENSE
└── .gitignore
```

## Author

Aisha Arina Jahin
This is a course project for **Python Programming (CS 2023)** at the University of Cincinnati
