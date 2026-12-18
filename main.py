# pycardz - base
# Created 12/16/26
# Edited 12/17/26
# [-1] == last char of str
# [:1] == first char of str
from random import randint
from colorama import *
init(autoreset=True)
cards=['1r', '2r', '3r', '4r', '5r', '6r', '7r', '8r', '9r', 'x4', 'rr', 'sr', 'w','1b', '2b', '3b', '4b', '5b', '6b', '7b', '8b', '9b', 'rb', 'sb',
       '1g', '2g', '3g', '4g', '5g', '6g', '7g', '8g', '9g', 'rg', 'sg','1y', '2y', '3y', '4y', '5y', '6y', '7y', '8y', '9y', 'ry', 'sy']

special_cards=["w","sy","sg","sr","sb","rr","rb","sb","rg"]
wild_cards=["x4"]

def pick(x):
    return x[randint(0,len(x)-1)]

class player:
    def __init__(self, p_type, name):
        self.hand=[]
        self.type=p_type
        self.name=name
        self.turn_skipped=False
        
        if self.turn_skipped:
            self.turn_skipped==False 
        
    def give_cards(self,amt):
        for i in range(amt):
            self.hand.append(pick(cards))
            
discard=pick(cards)
discarded=[]
draw_pile=[]
draw_pile=cards
num_cards=7
restart_turn=False

jeff=player(p_type="HUMAN",name="Jeff")
fred=player(p_type="BOT",name="fred")
players=[jeff,fred]
order=[jeff,fred]

def dist_cards(num_cards=7):
    for b in players:
        for i in range(num_cards):
            b.hand.append(pick(cards))
                
def loop():
    global discard, restart_turn
    color=Fore.WHITE
    if discard[-1] == "r":
        color=Fore.RED
    elif discard[-1] == "g":
        color=Fore.GREEN
    elif discard[-1] == "b":
        color=Fore.BLUE
    elif discard[-1] == "y":
        color=Fore.YELLOW
    elif discard in wild_cards:
        color=Fore.CYAN

    print("Discard:",color+("".join(discard)))
    for e in players:
        if len(e.hand) == 0:
            print("Player", e, "wins!")
            break
    for i in players:
        if i.type == "BOT":
            #print(str(i.name)+"'s hand:",i.hand)
            play_options=[]
            unusable_options=[]
            for a in i.hand: # Check every card from the bot's hand
                if a[-1] == discard[-1] or a[:1] == discard[:1] or any(a[:1] == f[:1] for f in discard): # Check if card color is the same as the discard's
                    play_options.append(a)
                    #print("play options:",play_options)
                else:
                    unusable_options.append(a)
                    #print("unusable options:",unusable_options)
            
            if len(play_options) >= 1:
                playing_card=pick(play_options)
                if any(playing_card[:1] == f[:1] for f in discard):
                    if players.index(i)+1 > len(players)-1:
                        drawer=players[0]
                    else:
                        drawer=players[players.index(i)+1]
                    drawer.give_cards(int(a[-1]))
                    print(drawer.name, "drew 4 cards")
                else:
                    discard=playing_card
                    i.hand.remove(playing_card)
                    print(i.name,"played",playing_card)
            '''else:
                print(i.name,"drew a card")
                i.hand.append(pick(cards))'''
                    
                    
        elif i.type == "HUMAN":
            while True:
                print("Your hand:", ", ".join(i.hand))
                play=input("Which card? (type d to draw) >>> ")
                
                if play == "d":
                    e=False
                    for d in i.hand:
                        #print("d:",d)
                        if d[-1] == discard[-1] or d[:1] == discard[:1]:
                            e==True
                            print("Invalid, you cannot draw at this time. Hint: ",d)
                            restart_turn=True
                            continue
                    if restart_turn:
                        restart_turn=False
                        continue
                        
                    if e == False:
                        drawn_card=pick(cards)
                        i.hand.append(drawn_card)
                        print("You drew",drawn_card)
                        break
                
                elif play[-1] == discard[len(discard)-1][-1] or play[-1] in wild_cards or play[:1] == discard[:1]:
                    if play in wild_cards: # Check if the card was a wild card, and if you can leaglly play it now
                        if len(play) > 1: # Exclude single letter cards, eg: W
                            for c in i.hand:
                                if c[-1] == discard[-1]:
                                    print("Invalid, must play a valid card. Hint:",c)
                                    continue
                                else:
                                    if players.index(i)+1 > len(players)-1:
                                        drawer=players[0]
                                    else:
                                        drawer=players[players.index(i)+1]
                                    drawer.give_cards(play[-1])
                                    print(drawer.name, "drew",play[:1],"cards")
                                    
                    for h in special_cards[-1]:
                        if play[-1] == h[-1]:
                            if play[-1] == "s":
                                i-=1
                                
                                
                    #discarded.append(play)
                    discard=play
                    i.hand.remove(play)
                    if play in wild_cards:
                        while True:
                            g=input("What color (r,g,b,y)? >>> ")
                            if g == "r" or g == "g" or g == "b" or g == "y":
                                discard=play+g
                            else:
                                print("Invalid color")
                                continue
                    print(i.name,"played",play)
                    break
                
                    '''elif play in wild_cards and play != discard[len(discard)-1]:
                    discarded.append(play)
                    i.hand.remove(play)
                    print(i.name,"played",play)
                    
                    drawer=players[players.index(i)+1]
                    drawer.give_cards(4)
                    print(drawer.name, "drew 4 cards")
                    print(fred.hand)
                    break'''
                    
                else:
                    print("Invalid play, try again")
                    continue
        

if __name__ == "__main__":
    dist_cards()
    while True: loop()
        
        