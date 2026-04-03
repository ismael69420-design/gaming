while True:
    import random
    user_action = input("enter a choice (gun, hammer, spear) : ")
    possible_actions = ["gun", "hammer", "spear"]
    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")

    if user_action == computer_action:
        print(f"Both players selected {user_action}. It's a tie!")
    elif user_action == "gun":
        if computer_action == "spear":
            print("my ex still misses me...but her aim is gettin' better!You win!")
        else:
            print("hammer time! You lose.")
    elif user_action == "hammer":
        if computer_action == "gun":
            print("hammer time! You win!")
        else:
            print("I’d tell you a spear joke, but I don’t want to jabber on.! You lose.")
    elif user_action == "spear":
        if computer_action == "hammer":
            print("I’d tell you a spear joke, but I don’t want to jabber on.! You win!")
        else:
            print("my ex still misses me...but her aim is gettin' better! You lose.")

    play_again = input("Play again? (y/n): ")
    if play_again.lower() != "y":
        break