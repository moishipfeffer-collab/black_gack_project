from cards.cards import generate_stack,shuffle_cards,show_card_value,deal_cards,drew_card
from game_run.play import gen_players,get_hands,check_21
from logs.logs import show_hand,stand_or_drow,show_win,calc_show_winner

def run_game():
    print("=== Blackjack ===")
    stack = generate_stack()
    shuffle_cards(stack)
    players = gen_players()
    hands = get_hands(players)
    deal_cards(stack,hands)
    while True:
        player_move = show_hand(hands[0])
        if check_21(player_move):
            show_win("comp")
            return
        if stand_or_drow() == "d":
            if player_move + 11 == 21:
                drew_card(stack,hands[0])
            else:
                drew_card(stack,hands[0])
        else:
            break
    print("\nComputers turn")
    while True:
        comp_move =  show_hand(hands[1],"comp")
        if check_21(comp_move):
            show_win("player")
            return

        if comp_move <= 17:
            drew_card(stack,hands[1],"comp")
        else:
            break
    if check_21(comp_move):
        show_win("player")
        return
    calc_show_winner(comp_move,player_move)





