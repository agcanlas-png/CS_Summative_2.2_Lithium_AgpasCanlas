
from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


# Create puzzle objects
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()


# Store puzzles in order
escape_puzzles = [
    cipher_terminal,
    logic_console,
    final_vault
]


# Display game instructions
def view_instructions():

    print("\n" + "=" * 45)
    print("             GAME INSTRUCTIONS")
    print("=" * 45)

    print("1. Solve all three puzzles to escape.")
    print("2. Complete puzzles in the correct order.")
    print("3. Each puzzle has three attempts.")
    print("4. Three incorrect answers lock the puzzle.")
    print("5. You cannot skip an unsolved puzzle.")

    print("=" * 45)


# Find the current puzzle
def get_current_puzzle():

    for puzzle in escape_puzzles:

        if not puzzle.get_status():
            return puzzle

    return None


# Display puzzle progress
def view_progress():

    print("\n" + "=" * 45)
    print("              PUZZLE PROGRESS")
    print("=" * 45)

    completed = 0

    for index, puzzle in enumerate(escape_puzzles, start=1):

        if puzzle.get_status():
            status = "SOLVED"
            completed += 1

        elif puzzle == get_current_puzzle():

            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"

        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name:<25} [{status}]")

    print("-" * 45)
    print(f"Completed: {completed}/{len(escape_puzzles)}")

    progress = int((completed / len(escape_puzzles)) * 100)

    print(f"Overall Progress: {progress}%")
    print("=" * 45)


# Display incorrect attempts
def view_attempts():

    print("\n" + "=" * 45)
    print("             ATTEMPT HISTORY")
    print("=" * 45)

    total_attempts = 0

    for puzzle in escape_puzzles:

        attempts = puzzle.get_attempts()

        remaining = max(0, 3 - attempts)

        print(f"\n{puzzle.puzzle_name}")
        print(f"Incorrect attempts: {attempts}")
        print(f"Remaining attempts: {remaining}")

        total_attempts += attempts

    print("\n" + "-" * 45)
    print(f"TOTAL INCORRECT ATTEMPTS: {total_attempts}")
    print("=" * 45)


# Run a puzzle
def run_puzzle(puzzle):

    puzzle.display_puzzle()

    user_answer = input("\nEnter your answer: ")

    if puzzle.check_answer(user_answer):

        print("\n" + "=" * 45)
        print("          CORRECT ANSWER!")
        print("          PUZZLE SOLVED!")
        print("=" * 45)

        return True

    else:

        attempts = puzzle.get_attempts()
        remaining = max(0, 3 - attempts)

        print("\nINCORRECT ANSWER!")

        if puzzle.is_locked_out():

            print("\n" + "!" * 45)
            print("          SECURITY BREACH!")
            print("       PUZZLE PERMANENTLY LOCKED")
            print("!" * 45)

        else:

            print(f"Incorrect attempts: {attempts}/3")
            print(f"Remaining attempts: {remaining}")

        return False


# Display victory message
def escape_success():

    print("\n" + "*" * 50)
    print("             CONGRATULATIONS!")
    print("*" * 50)

    print("\n       YOU HAVE ESCAPED THE LABORATORY!")

    print("\nAll three security challenges were completed.")
    print("The laboratory doors are now unlocked.")

    print("\n" + "*" * 50)


# Solve the current puzzle
def solve_current_puzzle():

    puzzle = get_current_puzzle()

    if puzzle is None:

        escape_success()
        return

    if puzzle.is_locked_out():

        print("\nACCESS DENIED!")
        print("This puzzle has been permanently locked.")
        print("You cannot proceed to the next challenge.")

        return

    result = run_puzzle(puzzle)

    if result:

        if get_current_puzzle() is None:

            escape_success()

        else:

            next_puzzle = get_current_puzzle()

            print("\nACCESS GRANTED!")
            print("The next challenge is now available.")
            print("Next puzzle:", next_puzzle.puzzle_name)

    else:

        print("\nReturn to the main menu to continue.")


# Display game information
def display_game_title():

    print("\n" + "=" * 45)
    print("       PISAY MYSTERY ESCAPE ROOM")
    print("=" * 45)
    print("      THREE PUZZLES. ONE ESCAPE.")
    print("=" * 45)
