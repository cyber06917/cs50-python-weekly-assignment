import random







value = None
level = 0

while True:
    try:
        if value is None:
            level = int(input("Level: "))

        if level >= 0:
            if value is None:
                guess = random.randint(1, level)
                value = "value"

            num = int(input("Guess: "))
            if num > guess:
                print("Too large!")

            if num < guess:
                print("Too small!")

            if num == guess:
                print("Just right!")
                break

    except ValueError:
        try:
            level = int(input("Level: "))
            value = None
        except ValueError:
            continue
        continue
