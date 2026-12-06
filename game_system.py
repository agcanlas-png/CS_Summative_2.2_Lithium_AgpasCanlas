
from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


# Create the puzzle objects
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()


# Store the puzzles in the correct order
escape_puzzles = [
    cipher_terminal,
    logic_console,
    final_vault
]


# Run any puzzle using polymorphism
def run_puzzle(puzzle):

    puzzle.display_puzzle()

    user_answer = input("\nEnter your answer: ")

    result = puzzle.check_answer(user_answer)

    if result:
        print("\nCORRECT! Puzzle solved!")
    else:
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts

        if puzzle.is_locked_out():
            print("\nSECURITY WARNING!")
            print("This puzzle is now permanently locked.")
        else:
            print("\nINCORRECT ANSWER!")
            print("Incorrect attempts:", attempts)
            print("Remaining attempts:", remaining)

    return result


# Identify the first unsolved puzzle
def get_current_puzzle():

    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle

    return None


# Display the progress of all puzzles
def view_progress():

    print("\n===== PUZZLE PROGRESS =====")

    found_unsolved = False

    for index, puzzle in enumerate(escape_puzzles, start=1):

        if puzzle.get_status():
            status = "SOLVED"

        elif not found_unsolved:
            found_unsolved = True

            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"

        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")


# Display incorrect attempts
def view_attempts():

    print("\n===== INCORRECT ATTEMPTS =====")

    total_attempts = 0

    for puzzle in escape_puzzles:

        attempts = puzzle.get_attempts()

        print(f"{puzzle.puzzle_name}: {attempts}")

        total_attempts += attempts

    print("----------------------------")
    print("Total Incorrect Attempts:", total_attempts)


# Display the escape success message
def escape_success():

    print("\n====================================")
    print("         ESCAPE SUCCESSFUL!")
    print("   You have unlocked the laboratory!")
    print("====================================")


# Solve the current puzzle
def solve_current_puzzle():

    puzzle = get_current_puzzle()

    if puzzle is None:
        escape_success()
        return

    if puzzle.is_locked_out():
        print("\nSECURITY WARNING!")
        print("This puzzle is permanently locked.")
        print("You cannot proceed to the next puzzle.")
        return

    result = run_puzzle(puzzle)

    if result:

        next_puzzle = get_current_puzzle()

        if next_puzzle is None:
            escape_success()
        else:
            print("\nThe next puzzle is now AVAILABLE!")
            print("Next challenge:", next_puzzle.puzzle_name)

    else:
        print("\nReturn to the main menu.")
