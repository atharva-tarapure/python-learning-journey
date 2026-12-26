
import random

def display_header():
    print("""====================================
        ROCK PAPER SCISSORS
====================================""")

    print("Welcome to Rock-Paper-Scissors!\n")
    print("Winning Rules:")
    print("Rock vs Paper -> Paper wins")
    print("Rock vs Scissors -> Rock wins")
    print("Paper vs Scissors -> Scissors wins\n")



choices = ["Rock", "Paper", "Scissor"]

#====================================
#ASK USER
#====================================

def get_user_choice():
    # global user_choice
    while True:
        print("""Choose your move:
        1. Rock
        2. Paper
        3. Scissors""")
        try:
            print("Enter your choice:")
            ask_user = int(input(">"))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue
        if ask_user not in [1,2,3]:
            print("Please choose between 1, 2, and 3.")
            continue
        break

    return ask_user

def check_user_input(user_choice):
    if user_choice == 1:
        print("You Chose : ROCK")
    elif user_choice == 2:
        print("You Chose :PAPER")
    else:
        print("You Chose :SCISSOR")


def computer_choice():
    print("Now It's Computer's Turn 👾 ")
    computer_move = random.choice(choices)
    print(f"computer Chosen : {computer_move}")
    return computer_move

#winner detection
def check_winner(computer_move,user_move):
    if (
            (computer_move == "Rock" and user_move == "Paper")
            or
            (computer_move == "Scissor" and user_move == "Rock")
            or
            (computer_move == "Paper" and user_move == "Scissor")

    ):
        print("USER WON 🎉")
        return "user"
    elif (
            (user_move == "Rock" and computer_move == "Paper")
            or
            (user_move == "Paper" and computer_move == "Scissor")
            or
            (user_move == "Scissor" and computer_move == "Rock")

    ):
        print("COMPUTER HAS WON 🎉")
        return "computer"
    elif user_move == computer_move:
        print("THIS GAME IS A TIE 👻")
        return "draw"

def display_scoreboard(user_score,computer_score,draws):
    print("\n" + "=" * 30)
    print("          SCOREBOARD")
    print("=" * 30)

    print(f"Player: {user_score}")
    print(f"Computer: {computer_score}")
    print(f"Draws: {draws}")

    print("=" * 30)

def main():
    user_score = 0
    computer_score = 0
    draws = 0

    display_header()
    while True:
        user_choice = get_user_choice()
        check_user_input(user_choice)
        user_move = choices[user_choice - 1]
        computer_move = computer_choice()
        print(f"\nPLAYER🧑: {user_move} 'V/S' COMPUTER 💻: {computer_move}")
        result = check_winner(computer_move,user_move)
        if result == "user":
            user_score += 1
        elif result == "computer":
            computer_score += 1
        elif result == 'draw':
            draws += 1

        display_scoreboard(user_score,computer_score,draws)

        while True:
            weather_continue = input("Play again? (Y/N): ").strip().lower()

            if weather_continue in ("y","n"):
                break
            print("Invalid input! Enter Y or N.")
        if weather_continue == "n":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
