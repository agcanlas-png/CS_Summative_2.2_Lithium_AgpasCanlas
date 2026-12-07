
from escape_puzzle import EscapePuzzle


class CipherPuzzle(EscapePuzzle):

    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("\n===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("Encrypted Message: QJTBZ")

        print("\nHint: Move each letter")
        print("one position backward in the alphabet.")
        print("Example: B becomes A.")

        print("\nEnter your decoded message.")

    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            return False

        user_answer = user_answer.strip().upper()

        if self.is_correct(user_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
