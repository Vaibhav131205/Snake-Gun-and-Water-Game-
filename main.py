# Snanke = s = -1
# Water = w = 0
# Gun = g = 1

import random

computer = random.choice([-1,0,1])

yourChoice = input("Enter your choice Snake 's', Water 'w', Gun 'g: " )

userDict = {"s":-1,"w":0,"g":1}
you = userDict[yourChoice]


reverseDict = {-1:"Snake",0:"Water",1:"Gun"}

print(f"You choose {reverseDict[you]} and Computer choose {reverseDict[computer]}")


if(you == computer ):
    print("It's a Draw")

else:
    if(computer == -1 and you == 1):
        print("You Win!")
    elif(computer == -1 and you == 0):
        print("You Loose!")
    elif(computer == 0 and you == -1):
        print("You Win!")
    elif(computer == 0 and you == 1):
        print("You Loose!")
    elif(computer == 1 and you == -1):
        print("You Loose!")
    elif(computer == 1 and you == 0):
        print("You Win!")


