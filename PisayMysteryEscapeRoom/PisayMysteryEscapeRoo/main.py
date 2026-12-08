import gvbhuygbjihbj.PisayMysteryEscapeRoo.game_system as game_system

def main():

while(True):
    print("\n=======================")
    print("")
    print("PISAY MYSTERY ESCAPE ROOM")
    print("")
    print("=========================")
    print("1. View Puzzle Progress")
    print("2. Solve Current Puzzle")
    print("3. View Incorrect Attempts")
    print("4. Exit Game")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        game_system.view_progress()
    elif choice == "2":
        game_system.solve_current_puzzle()
    elif choice == "3":
        game_system.view_attempts()
    elif choice == "4":
        print("Exiting the game. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")