
def adventure(choice):
    if choice == "Y":
        print("Great choice, run along the path.")
        print("Now that you've been walking along the path you have reached an impasse.")
        input_direction = input("Which direction shall you choose? (left or right): ").lower()
        impass(input_direction)
    else:
        ending_message()

def impass(direction):
    if direction == "left":
        print("The left path brought you to a steep mountain.")
        input_climb = input("Do you want to climb the mountain? (Y/N): ")
        left_path(input_climb)
    elif direction == "right":
        print("The right path brought you to...")
        print("A talking toad?")
        input_talk = input("Do you engage in a conversation or move on? (Y/N): ")
        right_path(input_talk)
    else:
        print("Since you couldn't choose a path, a bear came from nowhere to get you")

def left_path(climb):
    if climb == "Y":
        print("There's a beware sign at the the foot of the mountain.")
        double_check = input("Are you sure you want to go up the mountain? (Y/N): ")
        if double_check == "Y":
            print("Hope there's nothing scary waiting for you...")
        else:
            ending_message()
    else:
        ending_message()
def right_path(talk):
    if talk == "Y":
        print("Toad tells you to go ahead. There may be treasure ahead")
    else:
        ending_message()


def ending_message():
    print("Your road ends here. Better luck next time")
    

def main():
    print("*" * 45)
    print("")
    print("Welcome to Treasure Island!")
    print("")
    print("*" * 45)

    choice = input("Do you want to embark on an adventure? (Y/N): ")
    adventure(choice)

    try_again = input("Do you want to try again? (Y/N): ")
    while try_again == "Y":
        choice = input("Do you want to embark on an adventure? (Y/N): ")
        adventure(choice)
        try_again = input("Do you want to try again? (Y/N): ")

    print("Thanks for playing! Goodbye.")
    print("*" * 45)
if __name__ == "__main__":
    main()