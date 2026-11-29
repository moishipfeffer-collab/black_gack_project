def gen_players():
    while True:
        return {"player": [],"computer": []}

def get_hands(players:dict):
    hands = []
    for hand in players.values():
        hands.append(hand)
    return hands


def check_21(total):
    if total > 21:
        return True
    return False
