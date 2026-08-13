import random

def deal(deck, human, ai1, ai2):
    while len(deck) > 0:
        card_index = random.randint(0, (len(deck)-1))
        human.append(deck.pop(card_index))
        card_index = random.randint(0, (len(deck)-1))
        ai1.append(deck.pop(card_index))
        card_index = random.randint(0, (len(deck)-1))
        ai2.append(deck.pop(card_index))

def human_turn(player, opponent):
    print("Human turn")
    print("Enter 1 for card 1")
    print("Enter 2 for card 2")
    print("Enter 3 for card 3")
    choice = int(input("Enter your choice: "))
    while (choice != 1) and (choice != 2) and (choice != 3):
        print("Invalid input")
        choice = int(input("Enter your choice: "))
    player.append(opponent.pop(choice-1))

def ai_turn(player, opponent):
    choice = random.randint(1, 3)
    print(f"AI decision is: {choice}")
    player.append(opponent.pop(choice-1))

def check_win(human, ai1, ai2):
    for card in human:
        if human.count(card) >= 3:
             return "human wins"
    for card in ai1:
        if ai1.count(card) >= 3:
            return "ai1 wins"
    for card in ai2:
        if ai2.count(card) >= 3:
            return "ai2 wins"
    return "continue"




deck = [1, 1, 1, 2, 2, 2, 3, 3, 3]

human = []

ai1 = []

ai2 = []

new_game = "y"
while new_game == "y":
    deal(deck, human, ai1, ai2)
    print("Welcome to Shuffle Cards:")
    print("Number of players is 3 and total cards for each player are 3")
    print("Lets shuffle the cards")
    print("We have 2 AI players and 1 Human player")
    print(f"Player 1 AI Cards: {ai1}")
    print(f"Player 2 AI Cards: {ai2}")
    print(f"Player 3 Human Cards: {human}")
    print()
    round = 1
    continue_game = "continue"
    while continue_game == "continue":
        print(f"Round {round}")
        print("="*50)
        print()
        ai_turn(ai1, ai2)
        print(f"Player 1 cards: {ai1}")
        print(f"Player 2 cards: {ai2}")
        print()
        ai_turn(ai2, human)
        print(f"Player 2 cards: {ai2}")
        print(f"Human cards: {human}")
        print()
        human_turn(human, ai1)
        print(f"Human cards: {human}")
        print(f"Player 1 cards: {ai1}")
        print()
        round += 1
        continue_game = check_win(human, ai1, ai2)
        if continue_game == "human wins":
            print("Player 3 HUMAN WON!")
            print("Thanks for playing")
        elif continue_game == "ai1 wins":
            print("Player 1 AI WON!")
            print("Thanks for playing")
        elif continue_game == "ai2 wins":
            print("Player 2 AI WON!")
            print("Thanks for playing")
    deck = [1, 1, 1, 2, 2, 2, 3, 3, 3]
    human = []
    ai1 = []
    ai2 = []
    round = 1
    new_game = input("Do you want to play again:Y/N\n")
    while (new_game != "y") and (new_game != "n"):
        print("Invalid input")
        new_game = input("Do you want to play again:Y/N\n")
