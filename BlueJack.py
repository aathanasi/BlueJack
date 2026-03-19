import random
import os

BLUE_FILE = "blue_value.txt"

options = {
    "h" : "hit",
    "b" : "blue_hit",
    "s" : "stand"
}
# States the players options for what they are able to do

def read_blue_values(filename=BLUE_FILE):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(script_dir, filename)
# Look at one target from blue_value.txt per each round
#test

    values = []
    try:
        with open(full_path, "r") as f:
            for line in f:
                line = line.strip()
                if line.isdigit():
                    values.append(int(line))
    except FileNotFoundError:
        print("blue_value.txt not found. Switching target to 21.")
        return []

    if values:
        print(f"Loaded blue values: {values}")
    else:
        print("No valid blue values found. Switching target to 21.")

    return values
# Try catch to find the file blue_value, if there is none then the game will preset to origional BlackJack 21



def create_deck():
    deck = [n for n in range(1, 11)] * 4
    random.shuffle(deck)
    return deck
# Create a shuffled deck of numbers 1–10 multiplied by 4 as there's 4 coppies in each deck



def hand_value(hand):
    return sum(hand)
# Find the value of a deck


def show_hand(label, hand, target, hide=False):
    if hide:
        print(f"{label}: [hidden]")
    else:
        print(f"{label} total: {hand_value(hand)} (target {target})")
# Hides the opponent's hand until the player is done


def player_turn(deck, hand, target, blue_bonus):
    while True:
        print()
# Calculates everything during a player's turn and loops until player stands or busts


        total = hand_value(hand)
        show_hand("Your", hand, target)
# Calculates and shows player's total


        if total > target:
            print(f"You exceeded {target}. You busted!")
            break
# If player's total is greater than the target, the player busts


        print(f"Blue Bonus active: {blue_bonus}")
        choice = input("Choose: [h]it, [b]lue hit (2 cards), [s]tand: ").strip().lower()
# Tells the player if they have Blue Bonus and asks for their move, ignoring spaces or capital letters


        action = options.get(choice)

        if action == "stand":
            break
        elif action == "hit":
            hand.append(deck.pop())
        elif action == "blue_hit":
            if not blue_bonus:
                print("Blue Hit not available this round.")
                continue
            hand.append(deck.pop())
            hand.append(deck.pop())
        else:
            print("Invalid Choice!")

    return hand

# Player's move, able to hit, bluehit or stand 

def dealer_turn(deck, hand, target, player_total):
    dealer_decision = random.choice([True, False])
    dealer_goal = int(target * 0.8)

    while True:
        total = hand_value(hand)

        if total > target:
            break
            
        if dealer_decision:
            if total >= dealer_goal:
                break
        
        else:
            if total >= player_total:
                break
        hand.append(deck.pop())
    
    return hand
# Decides how the dealer will play. The dealer will either play safely stopping at 80% of the players total OR the dealer plays
# Agressively, meaning the dealer will go until they either bust or beat the player
# If the choice is true, it uses the first if statment and is calm. If the choice is false, it uses the else and is aggressive      


def play_round():
    global blue_values, blue_index
# Runs the round


    if blue_values:
        target = blue_values[blue_index]
        blue_index = (blue_index + 1) % len(blue_values)
    else:
        target = 21

    blue_bonus = target > 30
# Choices a target from the file, if there is none it defults to 21. 
# Also, it makes sure that the blue bonus ability is only available if the target is more than 30 



    print("\n--- NEW ROUND OF BLUEJACK ---")
    print(f"Target this round: {target}")
    if blue_bonus:
        print("Blue Bonus active!")
    else:
        print("No Blue Bonus this round")
# New round of Blue Jack header and states the rules (target, Blue Bonus)

    deck = create_deck()
    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]
# Makes a new deck and gives player and dealer two cards


    show_hand("Dealer", dealer_hand, target, hide=True)
    show_hand("Your", player_hand, target)
# Shows begining info, keeps dealer hidden


    player_turn(deck, player_hand, target, blue_bonus)
    player_total = hand_value(player_hand)
    if player_total > target:
        print("Dealer wins!")
        return
# Player starts, if busts game ends immediately



    print("\nDealer's turn...")
    show_hand("Dealer", dealer_hand, target)
    dealer_turn(deck, dealer_hand, target, player_total)
    dealer_total = hand_value(dealer_hand)
    show_hand("Dealer", dealer_hand, target)
# Dealer plays trying to reach target without going over


    print(f"\nYour final total:   {player_total}")
    print(f"Dealer final total: {dealer_total}")
# Final results


    if dealer_total > target:
        print("Dealer busts. You win!")
    elif dealer_total > player_total:
        print("Dealer wins!")
    elif dealer_total < player_total:
        print("You win!")
    else:
        print("It's a tie!")
# Decides winner


if __name__ == "__main__":
    blue_values = read_blue_values()
    blue_index = 0
#  Reads the Blue Values file and starts from the first line of the file


    while True:
        play_round()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing Blue Jack")
            break
# Keeps the game running until the user quits can be done by anything other than "y"