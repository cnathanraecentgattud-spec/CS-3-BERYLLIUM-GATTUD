class CodeVault(EscapePuzzle):
    def __init__(self, puzzle_name, answer, display_puzzle):
        super().__init__(puzzle_name, answer, display_puzzle)
        self.puzzle_name = "Final Security Lock"
        self.answer = "5152"

    
    def get_status():
        pass

    def get_attempts():
        pass

    def is_correct(user_answer):
        pass

    def is_locked_out():
       pass

    def display_puzzle(self):
            print("\n===== FINAL SECURITY LOCK =====")
            print("Combine the following clues:")
            print("1. Number of letters in the decoded message from Puzzle 1.")
            print("2. Original security code from Puzzle 2.")
            print("3. Number of puzzles before this vault.")
            print("Enter the final four-digit code:")

    def check_answer(user_answer):
        if is_locked_out() == True or get_status() == True:
            pass

          