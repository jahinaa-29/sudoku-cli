"""
NAME: AISHA ARINA JAHIN
UCID: JAHINAA
DATE: 12/14/25

"""

import random

# =======================
# CORE GAME CLASS
# =======================
class SudokuGame:
    """
    Main game controller class
    Handles puzzle generation, solving, and game state management
    """

    # Difficulty configuration (empty cells percentage)
    DIFFICULTY_MAP = {
        'easy': 0.3,  # 30% cells removed
        'medium': 0.5,  # 50% cells removed
        'hard': 0.7  # 70% cells removed
    }

    def __init__(self, difficulty='medium', original=None, solution=None, current=None):
        """Initialize game state - new or loaded"""
        self.difficulty = difficulty if difficulty in self.DIFFICULTY_MAP else 'easy'

        if original and solution and current:
            self.original_puzzle = original
            self.solution_grid = solution
            self.current_grid = current

        else:
            self.original_puzzle, self.solution_grid = self.generate_sudoku()
            self.current_grid = [row[:] for row in self.original_puzzle]

    # =======================
    # PUZZLE GENERATION
    # =======================
    def generate_sudoku(self):
        """Generate new puzzle and its solution"""
        """
        Purpose: Creates a valid Sudoku puzzle with a unique solution based on the selected difficulty level.
        Process Flow:
            Grid Initialization: Creates a 9x9 grid filled with zeros
            Populates the three diagonal 3x3 boxes with random valid numbers using fill_box()
            Complete Solution Generation: Uses completed function (solve_sudoku()) to create a fully solved grid
            Puzzle Creation: Removes numbers strategically based on difficulty:
                - Easy: ~30% cells removed (54-57 visible numbers)
                - Medium: ~50% removed (36-40 visible numbers)
                - Hard: ~70% removed (20-24 visible numbers)
        """
        # DEFAULT GRID
        grid = [[0 for _ in range(9)] for _ in range(9)]
        for n in range(0,9,3):
            self.fill_box(grid, n, n)

        # Call helper method to solve grid
        self.solve_sudoku(grid)

        # Make a shallow copy of the solution
        solution = [row[:] for row in grid]

        # Make a shallow copy of the new grid
        puzzle = [row[:] for row in solution]

        # Remove cells according to difficulty level
        remove_percentage = self.DIFFICULTY_MAP[self.difficulty]
        cells_to_remove = int(remove_percentage * 81)  # 9x9
        positions = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(positions) # Random removal

        # Set cells for removal to 0 (blank)
        for i in range(cells_to_remove):
            r, c = positions[i]
            puzzle[r][c] = 0

        return puzzle, solution


    def fill_box(self, grid, row, col):
        """Fill 3x3 box with random numbers"""
        nums = random.sample(range(1,10), 9) # Generates a list of 9 numbers in random order
        i = 0
        for r in range(row, row + 3):     # Iterates through the selected box
            for c in range(col, col + 3):
                grid[r][c] = nums[i]
                i += 1

    # =======================
    # SOLVING ALGORITHMS
    # =======================

    def solve_sudoku(self, grid):
        empty = self.find_empty_cell(grid)
        if not empty:
            return True
        row, col = empty

        for num in random.sample(range(1, 10), 9):
            if self.is_valid_move_in_grid(grid, row, col, num):
                grid[row][col] = num
                if self.solve_sudoku(grid):
                    return True
                grid[row][col] = 0
        return False

    # =======================
    # GAME STATE MANAGEMENT
    # =======================
    def find_empty_cell(self, grid=None):
        """Locate next empty cell coordinates"""
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    return (r, c)
        return None

    def is_valid_move_in_grid(self, grid, row, col, num):
        """Locate next empty cell coordinates"""
        """
        Purpose: Validates whether placing a number (num) at a specific position (row, col) in a Sudoku grid adheres to Sudoku's core rules.
        Rules Verified:
            - Row Uniqueness: num must not exist in the same row
            - Column Uniqueness: num must not exist in the same column
            - 3x3 Box Uniqueness: num must not exist in the containing 3x3 subgrid
        return true if all three rules satisfied, otherwise return false
        """
        for i in range(9):
            # Check row
            if grid[row][i] == num:
                return False

            # Check column
            elif grid[i][col] == num:
                return False

            # Check box
            r_box = (row // 3) * 3
            c_box = (col // 3) * 3

            for r in range(r_box, r_box + 3):
                for c in range(c_box, c_box + 3):
                    if grid[r][c] == num:
                        return False
        return True


    def is_valid_move(self, row, col, num):
        """Validate move against current grid"""

        # Check row
        if num in self.current_grid[row]:
            return False

        # Check column
        for r in range(9):
            if self.current_grid[r][col] == num:
                return False

        # Check box
        r_box = (row // 3) * 3
        c_box = (col // 3) * 3

        for r in range(r_box, r_box + 3):
            for c in range(c_box, c_box + 3):
                if self.current_grid[r][c] == num:
                    return False
        return True



    def is_complete(self):
        """Check if puzzle is fully populated"""
        for r in range(9):
            for c in range(9):
                if self.current_grid[r][c] == 0:   # Checks for any empty cell in the grid
                    return False
        return True

    # =======================
    # VISUALIZATION & IO
    # =======================
    def print_grid(self):
        """Display current grid with formatting"""
        divider = "+----------+----------+----------+"
        print("\nYour Current Game:")
        print(divider)
        for r in range(9):
            row_str = "|"
            for c in range(9):
                val = self.current_grid[r][c]
                cell = str(val) if val != 0 else " "
                row_str += f" {cell} "
                if (c+1) % 3 == 0:
                    row_str += " |"
            print(row_str)
            if (r+1) % 3 == 0:
                print(divider)


    def save_progress(self, filename):
        """Save game state to file"""
        """
        may add try-except
        """
        try:
            with open(filename, "w") as f:
                f.write(self.difficulty + "\n")
                for row in self.original_puzzle:
                    f.write(" ".join(map(str, row)) + "\n")
                for row in self.solution_grid:
                    f.write(" ".join(map(str, row)) + "\n")
                for row in self.current_grid:
                    f.write(" ".join(map(str, row)) + "\n")
            print(f"Game saved to {filename}")

        except Exception as e:
            print(f"Failed to save game: ", e)


    @classmethod
    def load_progress(cls, filename):
        """Load game state from file"""
        """
        may add try-except
        """
        try:
            with open(filename, "r") as f:
                lines = [line.strip() for line in f.readlines()]
            difficulty = lines[0]

            def parse_grid(start):
                return [list(map(int, lines[start + i].split())) for i in range(9)]

            original = parse_grid(1)
            solution = parse_grid(10)
            current = parse_grid(19)

            return cls(difficulty, original, solution, current)

        except Exception as e:
            print("File Loading Failed: ", e)
            return None



# =======================
# GAME INTERFACE
# =======================
def play_sudoku():
    print("Welcome to Sudoku!")
    print("Choose an option:")
    print("1. New Game")
    print("2. Load Game")
    choice = input("Enter 1 or 2: ").strip()

    game = None
    if choice == '1':
        difficulty = input("Choose difficulty (easy, medium, hard): ").lower()
        if difficulty not in SudokuGame.DIFFICULTY_MAP:
            print("Invalid difficulty. Using medium.")
            difficulty = 'medium'
        game = SudokuGame(difficulty)
    elif choice == '2':
        filename = input("Enter filename to load: ").strip()
        game = SudokuGame.load_progress(filename)
        if not game:
            print("Starting new medium game instead.")
            game = SudokuGame('medium')
    else:
        print("Invalid choice. Starting new medium game.")
        game = SudokuGame('medium')

    while True:
        game.print_grid()

        if game.is_complete():

            print("\nPuzzle complete.")
            break

        user_input = input("\nEnter move (row col num), 'save', 'load', or 'quit': ").strip().lower()

        if user_input == 'quit':
            print("Thanks for playing!")
            break
        elif user_input == 'save':
            filename = input("Enter filename to save: ").strip()
            game.save_progress(filename)
        elif user_input == 'load':
            filename = input("Enter filename to load: ").strip()
            loaded_game = SudokuGame.load_progress(filename)
            if loaded_game:
                game = loaded_game
                print("Game loaded!")
            else:
                print("Loading failed. Continuing current game.")
        else:
            try:
                parts = user_input.split()
                if len(parts) != 3:
                    raise ValueError("Enter 3 values separated by spaces")
                row = int(parts[0]) - 1
                col = int(parts[1]) - 1
                num = int(parts[2])

                if not (0 <= row <= 8 and 0 <= col <= 8 and 1 <= num <= 9):
                    raise ValueError("Values must be between 1-9")

                if game.original_puzzle[row][col] != 0:
                    print("Cannot modify original puzzle numbers!")
                    continue

                if not game.is_valid_move(row, col, num):
                    print("Invalid move! Conflict detected.")
                    continue

                game.current_grid[row][col] = num
                print("Move accepted!")

            except ValueError as e:
                print(f"Invalid input: {e}")


if __name__ == "__main__":
    play_sudoku()

