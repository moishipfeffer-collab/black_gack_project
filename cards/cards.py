import random

def generate_stack():
    stack = []
    types = ["H","D","C","S"]
    for t in types:
        for card in ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]:
            stack.append(f"{t}{card}")
    return stack

def shuffle_cards(stack:list):
    count = 0
    while count < 1000:
        index_1 = random.randint(0,51)
        index_2 = random.randint(0,51)
        if index_1 != index_2:
            keeper = stack[index_1]
            stack[index_1] = stack[index_2]
            stack[index_2] = keeper
            count += 1 

def show_card_value(card):
    try:
        if int(card[1]) > 1:
            return int(card[1])
        else:
            return 10
    except ValueError:
        if card[1] in ["J","Q","K"]:
            return 10 
        else:
            return "A"

def deal_cards(cards:list,hands:list[list]):
    for hand in hands:
        hand.append(cards.pop(0))
        hand.append(cards.pop(0))

def drew_card(cards:list,hand:list,comp:str | None = None):
    card = cards.pop(0)
    hand.append(card)
    card_val = show_card_value(card)
    if not comp:
        print(f"You drew: {card_val}")
    else:
        print(f"Computer draws: {card_val}")


