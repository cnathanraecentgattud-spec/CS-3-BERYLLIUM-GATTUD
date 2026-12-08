from abc import ABC, abstractmethod

class EscapeRoom(ABC):
    def __init__(self, puzzle_name, answer, solved, attempts):
        self.puzzle_name = puzzle_name
        self.__answer = str(answer)
        self.__solved = solved
        self.__attempts = attempts 

    def get_status():
        self.__solved = False
        return self.__solved

    def get_attempts():
        self.__attempts = 0
        return self.__attempts

    def is_correct(user_answer):
        if user_answer == self.__answer:

            def mark_solved():
                self.__solved = True
                return sef.__solved

        else:
            def record_attempt():
                if self.__attempts < 3:
                    self.__attempts += 1
                    return self.__attempts
                else:
                    return self.__attempts

    def is_locked_out():
        if self.__attempts == 3:
            return True

    @abstractmethod
    def display_puzzle():
        pass

    @abstractmethod
    def check_answer():
     pass

class CipherPuzzle(EscapeRoom):
    def __init__(self, puzzle_name, answer):
            super().__init__(puzzle_name, answer)
            self.puzzle_name = "Cipher Terminal"
            self.__answer = "PISAY"

    def get_status():
        pass
    
    def get_attempts():
        pass
    
    def is_correct(user_answer):
        pass

    def is_locked_out():
        pass

    def display_puzzle():
        print("===== CIPHER TERMINAL =====")
        print("\nDecode the encrypted message:" \
        "QJTBZ")
        print("\nHint: Move each letter one position backward in the alphabet.")

    def check_answer(user_answer):
        if is_locked_out() == True or get_status() == True:
            pass

class LogicPuzzle(EscapeRoom):
    def __init__(self, puzzle_name, answer):
                super().__init__(puzzle_name, answer)
                self.puzzle_name = "Logic Console"
                self.__answer = "15"
    
    def display_puzzle():
            print("===== LOGIC CONSOLE =====")
            print("\nA security code is multiplied by 3, \nthen increased by 12, \nThe result is 57.")
            print("\nWhat is the original security code?")
    
    def check_answer(user_answer):
        pass

    from abc import ABC, abstractmethod
