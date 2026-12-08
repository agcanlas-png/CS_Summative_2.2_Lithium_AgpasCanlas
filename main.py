
from game_system import (
    view_progress,
    solve_current_puzzle,
    view_attempts,
    view_instructions,
    display_game_title
)


def main():

    while True:

        display_game_title()

        print("\n1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Attempt History")
        print("4. Game Instructions")
        print("5. Exit Game")

        print("\n" + "-" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            view_progress()

        elif choice == "2":

            solve_current_puzzle()

        elif choice == "3":

            view_attempts()

        elif choice == "4":

            view_instructions()

        elif choice == "5":

            print("\nThank you for playing!")
            print("Game terminated.")
            break

        else:

            print("\nInvalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
