from player import Player
import json as js

players=[]

def create_player(name,p_type):
    try:
        file=open("players/"+str(name)+".pcs","x") # pcs = (p)py (c)card (s)s
        file.write('{'+f'"name":"{name}","type":"{p_type}"'+'}')
        file.close()
    except Exception as a:
        if a == FileExistsError:
            print("Error 1: File exists, change the player's name")
            exit()
        else:
            raise a

def load_player(filename):
    file=js.load(open("players/"+str(filename)))
    players.append(Player(file['type'],file['name']))
    
def return_players():
    return players

if __name__ == "__main__":
    create_player(input("Enter name >>> "),input("Enter type (HUMAN, BOT) >>> "))