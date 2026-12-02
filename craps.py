import random


goal = (7, 11)
not_goal = (2, 3, 12)
counter = 0
going = True


print("Get 7 or 11 to win but if you get 2, 3, or 12 you loose!")
print("If you reach 10 rolls on the counter you tie...")
while going == True:
    prompt = input("Click Enter to gamble!")
    num1 = random.randint(1,6)
    num2 = random.randint(1,6)
    total = (num1 + num2)
    counter = counter + 1
    print("You're total is: ", total)
    print("Rolls: ", counter)

    if counter == 1 and total not in (7, 11, 2, 3, 12):
        goal = (total,)
        not_goal = (7,)
        print("You're new goal is: ", goal)
    elif total in goal:
        going = False
        print("You Won!!! :D")
    elif total in not_goal:
        going = False
        print("You Lost! D:")