"""
Program: Dice Roller
Author: Safiyo Mohamed
Purpose: Creates a Die class that can roll random values based on number of sides
Date: June 28, 2026
"""

import random

class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        result = random.randint(1, self.sides)
        print(result)
        
def main():

    # 6-sided die
    print("6-sided die rolls:")
    die1 = Die(6)
    for i in range(10):
        die1.roll_die()

    print("\n10-sided die rolls:")
    die2 = Die(10)
    for i in range(10):
        die2.roll_die()

    print("\n20-sided die rolls:")
    die3 = Die(20)
    for i in range(10):
        die3.roll_die()


main()