def throw():
    import random
    return random.randint(1,6)

def roll(n=1):
    if n == 1:
        return throw()
    else:
        outcomes = []
        for i in range(n):
            outcomes.append(throw())
        return outcomes

def sum(dice):
    total = 0
    for i in dice:
        total = total + i
    return total

print("Single dice roll:", roll())
two_dice = roll(2)
print("Multi dice roll:", two_dice, "| Sum of dice:", sum(two_dice))