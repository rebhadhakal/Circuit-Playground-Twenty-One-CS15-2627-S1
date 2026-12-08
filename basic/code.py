from adafruit_circuitplayground.express import cpx
import random
player_score = 0
while True:
    player_total = 0
    dealer_total = 0
    player_turn = True
    stayed = False
    while player_turn:
        if cpx.button_a:
            card = random.randint(1, 10)
            player_total += card
            print("player drew:", card)
            print("player total:", player_total)
            if player_total == 21:
                print("player has 21")
                player_score += 2
                stayed = True
                player_turn = False
            elif player_total > 21:
                print("bust")
                player_turn = False
            while cpx.button_a:
                pass
        if cpx.button_b:
            print("stay")
            print("final total of player:", player_total)
            stayed = True
            player_turn = False
            while cpx.button_b:
                pass
    if stayed and player_total <21:
        print("dealer's turn")
        while dealer_total <17:
            dealer_card = random.randint(1, 10)
            dealer_total += dealer_card
            print("dealer drew:", dealer_card)
            print("dealer total:", dealer_total)
        if dealer_total >21:
            print("pkayer wins")
            player_score += 1
        elif player_total > dealer_total:
            print("player wins")
            player_score += 1
        elif dealer_total > player_total:
            print("dealer wins")
        else:
            print("tied")
#score
    print("players total:", player_total)
    print("dealers total:", dealer_total)
    print("score:", player_score)