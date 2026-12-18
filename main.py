# pycardz - base
# the main file, includes game loop
# [-1] == last char of str
# [:1] == first char of str
from colorama import *
from common import pick
from player import Player
init(autoreset=True)

cards=['1r', '2r', '3r', '4r', '5r', '6r', '7r', '8r', '9r', 'x4', 'rr', 'sr', 'w','1b', '2b', '3b', '4b', '5b', '6b', '7b', '8b', '9b', 'rb', 'sb',
       '1g', '2g', '3g', '4g', '5g', '6g', '7g', '8g', '9g', 'rg', 'sg','1y', '2y', '3y', '4y', '5y', '6y', '7y', '8y', '9y', 'ry', 'sy']

special_cards=["w","sy","sg","sr","sb","rr","rb","sb","rg"]
wild_cards=["x4"]

discard=pick(cards) # Set the discard pile
discarded=[] # Keep track of the previous discarded cards
draw_pile=[] # Cards not currently in use
draw=""
#draw_pile=cards
num_cards=7 # Starting cards

jeff=Player(p_type="HUMAN",name="Jeff")
fred=Player(p_type="BOT",name="fred")
players=[jeff,fred]
order=[jeff,fred]


def dist_cards(input_list, num_cards=7):
    for b in players:
        for i in range(num_cards):
            k=pick(input_list)
            b.hand.append(k)
            input_list.remove(k)
    draw=pick(input_list)
    input_list.remove(draw)
            
def set_draw_pile(input_list,output_list):
    for j in input_list:
        if j not in wild_cards:
            output_list.append(j) # Todo: add a condition at the top
            output_list.append(j) # Append twice, so there are 2 of each normal card
        else:
            if j == "x4":
                for i in range(4):
                    output_list.append(j)
            if j == "w":
                for i in range(8):
                    output_list.append(j)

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
                    
                else:
                    print("Invalid play, try again")
                    continue
        

if __name__ == "__main__":
    set_draw_pile(cards, draw_pile)
    dist_cards(draw_pile)
    while True: loop()
        
        