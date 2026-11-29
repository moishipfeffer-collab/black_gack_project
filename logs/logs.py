from cards.cards import show_card_value

def stand_or_drow():
    while True:
        choise = input("Draw or stand? [d/s]: ")
        if choise.lower() in ["d","s"]:
            return choise 
        print("Not valid choise")

def show_values(values):
    for val in values:
        print(val,end=", ")

def show_hand(hand,comp:str | None = None):
    count = 0
    values = []
    for i in range(len(hand)):
        value = show_card_value(hand[i])
        values.append(value)
        if value != "A":
            count += value
        else:
            if count + 11 <= 21:
                value = 11
            else:
                value = 1
            count += value
    if not comp:
        print(f"Your hand:",end=" ")
    else:
        print(f"Computers hand:",end=" ")
    show_values(values)
    print(f" | Total: {count}") 
    return count       
    
def show_win(winner:str):
    print(f"{winner.upper()} IS THE WINNER")

def calc_show_winner(comp,player):
    print(f"\nFinal score: You {player}| Computer {comp}")
    if comp > player:
        print("COMPUTER IS THE WINNER!")
    else:
        print("YOU WIN!")
