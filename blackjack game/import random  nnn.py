import random

def deal_cards():
    cards = ['11', '2', '3', '4', '5', '6', '7', '8', '9', '10', '10', '10', '10']
    card = random.choice(cards)
    return int(card)

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0  # Blackjack condition

    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)  # Change Ace from 11 to 1

    return sum(cards)

def play_blackjack():
    user_cards = []
    computer_cards = []

    # Deal initial cards
    for _ in range(2):
        user_cards.append(deal_cards())
        computer_cards.append(deal_cards())

    user_score = calculate_score(user_cards)
    computer_score = calculate_score(computer_cards)

    game_over = False 
    while not game_over:
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or user_score > 21:
            game_over = True
        else:
            should_continue = input("Type 'y' for another card or 'n' to pass: ").lower()
            if should_continue == "y":
                user_cards.append(deal_cards())
                user_score = calculate_score(user_cards)
            else:
                game_over = True

    # Computer's turn
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_cards())
        computer_score = calculate_score(computer_cards)

    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")

    # Determine the outcome
    if user_score > 21:
        print("You lose!")
    elif computer_score == 0 or (computer_score > user_score and computer_score <= 21):
        print("You lose!")
    elif user_score > computer_score:
        print("You win!")
    elif user_score == computer_score:
        print("It's a draw!")
    else:
        print("You lose!")

#if __name__ == "__main__":
    #play_blackjack()
