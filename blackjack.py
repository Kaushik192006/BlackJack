import random
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
def play_the_game(user_cards,computer_cards):
    print(("welcome to the blackjack game!").upper())
    def card_collector():
        for i in range(2):
            random1 = random.choice(cards)
            random_again = random.choice(cards)
            user_cards.append(random1)
            if i ==1:
                print(f" Your cards are {user_cards} ")
                if input("Will you take another card?Remember it's a risk! Type 'y' or 'n' :") == "y":
                    user_cards.append(random_again)
                    if sum(user_cards) > 21 and user_cards[len(user_cards)-1] == 11:
                        user_cards.remove(11)
                        user_cards.append(1)
                    print(f"Your final cards are {user_cards} \n")
                else:
                    print(f" Your final cards are {user_cards} \n")
        if input("please click space and enter to continue :") == " ":
            for j in range(5):
                random1 = random.choice(cards)
                computer_cards.append(random1)

                if j >=1:
                    if sum(computer_cards) > 17:
                        break
            print(f"\n Computer's cards are {computer_cards}")   
    card_collector()     

    def result(user_cards,computer_cards):
        if sum(user_cards) == 21 and len(user_cards) == 2:
            return (" You win the game with a blackjack! Congratulations!!")
        if sum(computer_cards) == 21 and len(computer_cards) == 2:
            return (" Computer wins the game with a blackjack! Sorry, please try again")
        elif sum(user_cards) > 21:
            return ("Computer wins! Sorry")
        elif sum(computer_cards) > 21:
            return ("Congratulations! You win")
        elif sum(user_cards) > sum(computer_cards):
            return ("You win! Congratulations")
        elif sum(computer_cards) > sum(user_cards):
            return ("Computer wins! Sorry")
        else:
            return ("Its a draw")



    l =result(user_cards,computer_cards)
    print("\n"*2)  
    print(l)  
    if input("\n Would you like to play this game again!Type 'y' or 'n':") == 'y':
        print("\n" *20)
        play_the_game([],[])
play_the_game([],[])
