# sudoki-cli

## Description
A terminal-based Sudoku game written in Python. It generates a new puzzle each time, checks your moves against the Sudoku rules, and lets you save and resume your progress.

## Features

- Randomized puzzle generation using a backtracking solver
- Three difficulty levels: easy, medium, hard
- Move validation for row, column, and 3x3 box rules
- Original puzzle numbers are locked and can't be changed
- Save and load game progress from a plain text file
- Clean grid printout in the terminal
- No external dependencies (standard library only)

## How to Run
Requires Python 3 or newer.
```bash
git clone https://github.com/jahinaa-29/sudoku-cli.git
cd sudoku-cli
python3 sudoku.py
```
You'll be prompted to start a new game or load a saved one. Enter moves as:

## Guide to Playing
### How to Play
Enter a move as `row col num`. All three values must be between 1 and 9.

```
Enter move (row col num), 'save', 'load', or 'quit': 4 6 9
```

This places a 9 in row 4, column 6. A move is rejected, and the board is left unchanged, if:
- the number already appears in that row, column, or 3x3 box
- the cell is one of the original puzzle numbers
- the input isn't three numbers between 1 and 9

### Commands
| Command | Description |
|---|---|
| `row col num` | Place a number on the board (e.g. `4 6 9`) |
| `save` | Save your progress (you'll be asked for a filename) |
| `load` | 	Load a saved game (you'll be asked for a filename) |
| `quit` | 	Exit the game |

### Difficulty
| Level | Cells Removed |
|---|---|
| `easy` | 	30% (24 blank cells) |
| `medium` | 	50% (40 blank cells) |
| `hard` | 	70% (56 blank cells) |

### Example
```
Your Current Game:
+----------+----------+----------+
| 5  3     |    7     |          |
| 6        | 1  9  5  |          |
|    9  8  |          |    6     |
+----------+----------+----------+
| 8        |    6     |       3  |
| 4        | 8     3  |       1  |
| 7        |    2     |       6  |
+----------+----------+----------+
|    6     |          | 2  8     |
|          | 4  1  9  |       5  |
|          |    8     |    7  9  |
+----------+----------+----------+
```

## How it Works
- Generation: the three diagonal 3x3 boxes are filled with random numbers, then a backtracking solver fills in the rest to produce a complete valid grid. Cells are then removed at random according to the chosen difficulty.
- Validation: each move is checked against the row, column, and 3x3 box of the current board before it is applied.
- Saving: the difficulty, original puzzle, solution, and current board are written to a text file (28 lines). Loading reads them back in.


## Project Structure

```
sudoku-project/
├── sudoku.py       # Main game logic and CLI
├── README.md
├── LICENSE
└── .gitignore
```

## Future Improvements
- A hint command (the solution is already stored with each game)
- A way to erase a number
- Check that each generated puzzle has exactly one solution
- An undo command
- A timer and a completion message with your solve time

## Author

Aisha Arina Jahin  
This is a course project for **Python Programming (CS 2023)** at the University of Cincinnati
