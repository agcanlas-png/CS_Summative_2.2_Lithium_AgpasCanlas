from escape_puzzle import EscapePuzzle


class CodeVault(EscapePuzzle):

    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("\n" + "=" * 45)
        print("          FINAL SECURITY VAULT")
        print("=" * 45)

        print("\nThe laboratory's final security system")
        print("requires a four-digit access code.")

        print("\nYou must combine the clues from")
        print("the previous two puzzles.")

        print("\nCLUE 1:")
        print("How many letters are in PISAY?")

        print("\nCLUE 2:")
        print("What was the answer to the Logic Console?")

        print("\nCLUE 3:")
        print("How many puzzles came before this vault?")

        print("\nCombine your answers in the same order.")
        print("Enter the four-digit access code.")

        print("=" * 45)

    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            return False

        user_answer = user_answer.strip()

        # Validate the input
        if not user_answer.isdigit():
            print("ERROR: Numbers only!")
            self.record_attempt()
            return False

        if len(user_answer) != 4:
            print("ERROR: Enter exactly four digits!")
            self.record_attempt()
            return False

        # Check the answer
        if self.is_correct(user_answer):
            self.mark_solved()
            return True

        else:
            self.record_attempt()
            return False


        
