#imports the library
from pykeyboard import PyKeyboard
#import the sleep function
import time
#initialize the keyboard simulator
keyboard = PyKeyboard()


while(True):
    keyboard.tap_key('1')
    print('pressed 1')

    time.sleep(2)

    keyboard.tap_key('2')
    print('pressed 2')

    time.sleep(2)