import random
import art
print(art.logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
deal_card = random.choice(cards)
deal_card_2 = random.choice(cards)
deal_card_3 = random.choice(cards)
computer_deal_card = random.choice(cards)
computer_deal_card_2 = computer_deal_card + random.choice(cards)
score = deal_card + deal_card_2
score_2 = deal_card + deal_card_2 + deal_card_3

def blackjack():
    game = True

    while game:
        player_choice = input("Do you want to play a game of black jack? Type 'y' or 'n' ").lower()
        if player_choice == "y":
            print(f"Your cards: [{deal_card}, {deal_card_2}], current score: {score}")
            print(f"Computer's first card: {computer_deal_card}")

            player_choice_2 = input("Type 'y' to get another card, type 'n' to pass ").lower()
            if player_choice_2 == "y":
                print(f"Your final hand: [{deal_card}, {deal_card_2}, {deal_card_3}], final score: {score_2}")
                print(f"Computer's final hand: [{computer_deal_card_2}], final score: {computer_deal_card_2}")

                player_final_score = score_2
                computer_final_score = computer_deal_card_2
                if player_final_score > 21:
                    print("You lose 😢")
                elif player_final_score == computer_final_score:
                    print("Push")
                elif player_final_score == 21:
                    print("Black Jack!")
                else:
                    print("You win 😁")
            else:
                print("Game Over")
        else:
            game = False
            print("\n" * 100)

blackjack()




