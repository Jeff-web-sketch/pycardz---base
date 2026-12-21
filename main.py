# pycardz - base
# Version 1.1.3 alpha
# the main file, includes game loop

# [-1] == last char of str
# [:1] == first char of str

# Todo: add actions for skips and reverses, ect.

# Import libs
from colorama import *
from common import pick
from player import Player
from random import shuffle
from player_util import *
import os
init(autoreset=True)

# Set vars
# Cards (excluding wild cards) are formatted with number or first letter of name of card, and then the color
cards=['1r', '2r', '3r', '4r', '5r', '6r', '7r', '8r', '9r','1b', '2b', '3b', '4b', '5b', '6b', '7b', '8b', '9b',
       '1g', '2g', '3g', '4g', '5g', '6g', '7g', '8g', '9g','1y', '2y', '3y', '4y', '5y', '6y', '7y', '8y', '9y']
        # removed 'x4' because not working, , 'rr', 'sr', 'w', 'w', 'rg', 'sg', 'ry', 'sy'

special_cards=["w","sy","sg","sr","sb","rr","rb","sb","rg"] # Define which cards have speical actions
wild_cards=["x4"] # Define which cards have the color picker once played

discard=pick(cards) # Set the discard pile
discarded=[] # Keep track of the previous discarded cards
draw_pile=[] # Cards not currently in use
num_normal_cards=2 # Determine the number of each 'normal' card, cards like 1-9
num_cards=7 # Starting cards
game_over=False # Used in main loop
round_num=0 # Show what round you are on
winner="" # Show who the winner is
keep_playing=True # Keep playing even after the winner is determined
restart_turn=False # Determine if the player's turn needs to be restarted
leader_board=[] # Keep track of the winners, only if keep_playing is set to true

# Load players
for o in os.listdir("players/"):
    if o.endswith(".pcs"):
        try:
            load_player(o)
        except Exception as p:
            print(Fore.RED+str(p))
            
players=return_players()
all_players=players

def dist_cards(input_list, num_cards=7, shuffles=10):
    for b in players:
        for i in range(shuffles): # Make sure the cards are really shuffled
            shuffle(input_list)
        for i in range(num_cards):
            k=pick(input_list)
            b.hand.append(k)
            input_list.remove(k)
            
def set_draw_pile(input_list,output_list,num_normal_cards=2):
    for j in input_list:
        if j not in wild_cards:
            for i in range(num_normal_cards):
                output_list.append(j)
 
        else:
            if j == "x4":
                for i in range(4):
                    output_list.append(j)
            if j == "w":
                for i in range(8):
                    output_list.append(j)

def loop():
    global discard, restart_turn, round_num
    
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
    print("-----------------------")
    round_num+=1
    print(Fore.YELLOW+f"Round: {round_num}")
    print(color+f"Discard: {(''.join(discard))}")
    
    if len(draw_pile) <= 10: # Handle reshuffling the discard pile when you run out of cards
        print(Fore.LIGHTMAGENTA_EX+"Reshuffling cards")
        # add stuff to reshuffle
        shuffled_deck=[]
        for m in range(10): # Shuffle the discard a bunch before replenishing the draw pile
            discarded.shuffle()
        for n in discarded:
            if n != discard:
                draw_pile.append(n)
        discarded.clear()
    
    for i in players:
        while True:
            if len(i.hand) <= 0:
                print(Fore.MAGENTA+"Player", Fore.MAGENTA+i.name, Fore.MAGENTA+"wins!")
                winner=i.name
                game_over=True
                break
            if i.type == "HUMAN":
                print(Fore.MAGENTA+f"Your hand:  {', '.join(i.hand)}")
            if i.type == "HUMAN":
                play=input("Which card? (type d to draw) >>> ")
            elif i.type == "BOT":
                for l in i.hand:
                    if l[-1] == discard[-1] or l[:1] == discard[:1]:
                        play=l
                        break
                    else:
                        if l in wild_cards:
                            pass # Todo: add stuff
                        else:
                            play="d" # Have the bot draw a card
            else:
                raise Exception("Invalid player type:",i.type)
                
            
            if play == "d":
                e=False
                for d in i.hand:
                    if d[-1] == discard[-1] or d[:1] == discard[:1]:
                        e=True
                        print("Invalid, you cannot draw at this time. Hint: ",d)
                        restart_turn=True
                        break
                
                if e == False:
                    drawn_card=pick(draw_pile)
                    i.hand.append(drawn_card)
                    draw_pile.remove(drawn_card)
                    print(i.name,"drew",drawn_card)
                    e=True
                    break
                
            if restart_turn:
                restart_turn=False
                continue
            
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
                            if players.index(i)+2 > len(players)-1:
                                i = players[0]
                                #order.remove(players.index(i))
                            else:
                                i = players.index(i+2)
                            
                            #i-=1
                            
                # Change the discard, and update hand        
                discarded.append(play)
                discard=play
                try:
                    i.hand.remove(play)
                except Exception as k:
                    print(Fore.RED+str(k))
                # Check what color the player wants to do if they played a wild card. For bots, it just picks a color
                if play in wild_cards:
                    while True:
                        if i.type == "HUMAN":
                            g=input("What color (r,g,b,y)? >>> ")
                            if g == "r" or g == "g" or g == "b" or g == "y":
                                discard=play+g
                            else:
                                print("Invalid color")
                                continue
                        else:
                            discard=pick(["r","g","b","y"])
                        
                print(i.name,"played",play)
                break
                
            else:
                print("Invalid play, try again")
                continue
        

if __name__ == "__main__":
    set_draw_pile(cards, draw_pile)
    dist_cards(draw_pile)
    if keep_playing:
        for i in players:
            if len(players) > 1:
                game_over=False
                if winner != "":
                    players.remove(winner)
                    winner=""
                    leader_board.append(winner)
                while not game_over: loop()
    else:
        while not game_over: loop()
        exit()
    for q in leader_board:
        print(str(i+1)+q)
    
    
