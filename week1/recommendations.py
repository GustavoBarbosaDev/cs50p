def main():
    difficulty = input("Difficult or Casual? ")
    players = input("Multiplayer or Singleplayer? ")

    if difficulty == "Difficult":
        if players == "Multiplayer":
            recommend("League of Legends")
        elif players == "Singleplayer":
            recommend("Dark Souls")
        else:
            print("Enter a valid player mode: 'Multiplayer' or 'Singleplayer'.")
    elif difficulty == "Casual":
        if players == "Multiplayer":
            recommend("Among Us")
        elif players == "Singleplayer":
            recommend("Stardew Valley")
        else:
            print("Enter a valid player mode: 'Multiplayer' or 'Singleplayer'.")
    else:
        print("Enter a valid difficulty level: 'Difficult' or 'Casual'.")


def recommend(game):
    print(f"We recommend you play {game}!")


main()