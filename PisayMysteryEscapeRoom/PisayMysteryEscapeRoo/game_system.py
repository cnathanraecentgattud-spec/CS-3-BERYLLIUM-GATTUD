import Cipher_Puzzle, Code_Vault, Logic_Puzzle

class Cipher_Puzzle:
    cipher_terminal 

class Logic_Puzzle:
    logic_console

class Code_Vault:
    final_vault

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):

    display_puzzle(puzzle)
    user_answer = input("Enter your answer: ")

    check_answer(user_answer)
    if user_answer == self.__answer:
        print("Correct! You've solved the puzzle.")
        self.__solved = True
        return self._solved

    else:
        print("Incorrect answer. Please try again.")
        print(f"Incorrect attempts: {self.attempts}, Attempts remaining: {3 - self.attempts}")

        if self.__attempts == 3:
            print("You have surpassed the amount of allotted attempts. You are now locked out.")
        self.__solved = False
        return self.__solved

for puzzle in escape_puzzles:
    run_puzzle(puzzle)


def get_current_puzzle():
    for puzzle in escape_puzzles:
        if puzzle.solved == False:
            return puzzle
    return None
   

def view_progress(): 

    current_puzzle = get_current_puzzle()
    print("===== PUZZLE PROGRESS =====")
    for i, puzzle in enumerate(escape_puzzles, start=1):

        if puzzle.solved == True:
            puzzleStatus = "SOLVED"

        elif puzzle == current_puzzle: 
            if puzzle.attempts >= 3:
                puzzleStatus = "SECURITY LOCKED"

            else:
                puzzleStatus = "AVAILABLE"

        else: 
            puzzleStatus = "LOCKED"

        print(f"{i}. {puzzle.puzzle_name} - {puzzleStatus}")

def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    for puzzle in escape_puzzles:
        print(f"{puzzle.puzzle_name} - {puzzle.attempts}")
    print("--------------------------------")
    for puzzle in escape_puzzles:
        total_attempts = sum(puzzle.attempts for puzzle in escape_puzzles)
    print(f"Total Incorrect Attempts: {total_attempts}")

def solve_current_puzzle():
    current_puzzle = get_current_puzzle()
    if current_puzzle is None:
        print("All puzzles have been solved.")
    elif current_puzzle.attempts >= 3:
        print(f"You have surpassed the amount of allotted attempts for {current_puzzle.puzzle_name}. You are now locked out.")
    else:
        run_puzzle(current_puzzle)
        if current_puzzle.solved == True:
            print(f"You have solved the puzzle: {current_puzzle.puzzle_name}")

            if get_current_puzzle() is not None:
                print("The next puzzle is now available!.")
            else:
                print("Congratulations! You have solved all the puzzles and completed the escape room.")

        else:
            print("Incorrect answer. Returning to main menu.")

             