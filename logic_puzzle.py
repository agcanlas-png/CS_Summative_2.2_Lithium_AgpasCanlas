
from escape_puzzle import EscapePuzzle


class LogicPuzzle(EscapePuzzle):

    def __init__(self):
        super().__init__("Logic Console", "15")

    def display_puzzle(self):
        print(f"Logic Puzzle")
        print(f"A security code is multiplied by 3,")
        print(f"then increased by 12.")
        print(f"The result is 57.")
        print(f"")
        print(f"Equation: 3x + 12 = 57")
        print(f"Find the value of x.")
        print(f"Enter your answer as a whole number.")
        print(f"You have 3 attempts to solve this puzzle.")

    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            return False

        try:
            user_answer = int(user_answer.strip())

            if self.is_correct(user_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                print(f"Attempts remaining: {self.get_remaining_attempts()}")
                return False

        except ValueError:
            self.record_attempt()
            print(f"Please enter a valid whole number.")
            print(f"Attempts remaining: {self.get_remaining_attempts()}")
            return False

