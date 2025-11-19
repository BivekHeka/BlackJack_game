import random
import os

def clear_console():
    """Clears the console (Windows only)."""
    os.system('cls')

def print_banner():
    """Prints a simple Blackjack banner."""
    print("#############################")
    print("     WELCOME TO BLACKJACK    ")
    print("#############################\n")

def deal_card():
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    return random.choice(cards)

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(u_score, c_score):
    if u_score > 21 and c_score > 21:
        return "You went over. You lose!"
    if u_score == c_score:
        return "Draw!"
    elif c_score == 0:
        return "Lose, opponent has Blackjack 😱"
    elif u_score == 0:
        return "Win with a Blackjack 😎"
    elif u_score > 21:
        return "You went over. You lose 😭"
    elif c_score > 21:
        return "Opponent went over. You win 😁"
    elif u_score > c_score:
        return "You win 😃"
    else:
        return "You lose 😤"

def play_game():
    user_cards = []
    computer_cards = []
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"\nYour cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card or Type 'n' to pass: ").lower()
            if user_should_deal == "y":
                new_card = deal_card()
                user_cards.append(new_card)
                print(f"You drew a {new_card}. Your cards now: {user_cards}")
            else:
                is_game_over = True

    # Computer draws until 17 or higher
    computer_score = calculate_score(computer_cards)
    while computer_score != 0 and computer_score < 17:
        new_card = deal_card()
        computer_cards.append(new_card)
        computer_score = calculate_score(computer_cards)

    print(f"\nYour final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))

# Main loop with console clearing and banner
while input("\nDo you want to play a game of Blackjack? Type 'y' or 'n': ").lower() == "y":
    clear_console()
    print_banner()
    play_game()
