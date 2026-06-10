import os
import random
import re
import sys
import csv



def randitem(filename):
    if filename == 'guests':
        rfile = open("Y:/guests.txt", "r")
    else:
        rfile = open("F:/MemedHams/Scripts/Code/" + filename + ".txt", "r")
    data = rfile.read().splitlines()
    random.shuffle(data)

    # replacing end splitting the text 
    # when newline ('\n') is seen.
    # List = data.split("\n")
    rfile.close()

    item = random.choice(data)

    return item

sonacount = 10
guestFile = "Y:/guests.txt"

def makeFurry():
    """Generates a random furry."""
    adjective = randitem('adjectives')
    colour = randitem('colours')
    animal = randitem('animals')
    furry = f"{adjective} {colour} coloured {animal}"
    return furry

furryMods = [
    f'Skinner has rented out his kitchen for another furry convention and with the profit commissioned his new fursuit. He reveals his fursona is a {makeFurry()}. Chalmers reveals his fursona is a {makeFurry()}.',
    f'Skinner and Chalmers are at a furry convention. Skinner reveals his fursona is a {makeFurry()}. Chalmers reveals his fursona is a {makeFurry()}.',
    f'Skinner has been commissioned to make a fursuit of his own fursona, a {makeFurry()}. Chalmers turns out to be the artist and delivers the suit while in his own fursuit, a {makeFurry()}.',
    f'Skinner references his fursona, a {makeFurry()}. He wants to switch things up, and asks Chalmers opinion on a new fursona, a {makeFurry()}.',
    f'Skinner\'s Fursona, a {makeFurry()} has come to life, and is causing mischief around town! Only Chalmers\' fursona, a {makeFurry()} can stop the madness!',

]
#print(furryMods)
while sonacount > 0:
    #print(f'a {randitem('adjectives')} {randitem('colours')} coloured {randitem('animals')} ')
    print(f"{randitem('guests')} assigned fursona is a {makeFurry()}.")
    sonacount -= 1