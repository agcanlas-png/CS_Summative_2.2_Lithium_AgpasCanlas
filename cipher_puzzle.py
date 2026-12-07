
from escape_puzzle import EscapePuzzle


class CipherPuzzle(EscapePuzzle):

    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print(f"Cipher Puzzle")
        print(f"Decode the encrypted message:")
        print(f"QJTBZ")
        print(f"")
        print(f"Hint: Move each letter one position backward in the alphabet.")
        print(f"For example, C becomes B and B becomes A.")
        print(f"You have 3 attempts to solve this puzzle.")
        print(f"Enter your decoded message.")

    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            return False

        user_answer = user_answer.strip().upper()

        if self.is_correct(user_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            print(f"Attempts remaining: {self.get_remaining_attempts()}")
            return False
