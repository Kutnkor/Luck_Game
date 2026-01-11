import random

balance = int(input("Please enter your balance: "))

possible1 = ("7", "8", "9", "1", "2", "3", "4", "5", "6")
possible2 = ("7", "8", "9", "1", "2", "3", "4", "5", "6")
possible3 = ("7", "8", "9", "1", "2", "3", "4", "5", "6")

wins = 0
losses = 0

while True:

    a = random.choice(possible1)
    b = random.choice(possible2)
    c = random.choice(possible3)

    bet = int(input("Enter the amount you want to bet: "))

    balance = balance - bet

    if a == "7" and b == "7" and c == "7":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "6" and b == "6" and c == "6":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "5" and b == "5" and c == "5":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "4" and b == "4" and c == "4":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "3" and b == "3" and c == "3":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "2" and b == "2" and c == "2":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "1" and b == "1" and c == "1":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "9" and b == "9" and c == "9":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    elif a == "8" and b == "8" and c == "8":
        print(f"Computer rolled {a}-{b}-{c}, result: you won")
        wins += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = 4 * bet + balance

    else:
        print(f"Computer rolled {a}-{b}-{c}, result: you lost")
        losses += 1
        print(f"{wins} rounds won, {losses} rounds lost. {balance} TL remaining")
        balance = balance - bet

    if balance == 0:
        break

