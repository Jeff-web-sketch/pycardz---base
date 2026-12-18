# player.py
# defines the basic structure of a player
from .common import pick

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