# Common.py
# holds common defs used a lot
from random import randint

def pick(x):
    return x[randint(0,len(x)-1)]
