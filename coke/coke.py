total = 0
change_given = False  # Track if change was already shown

for i in range(100):  # Max 100 tries, just in case
    if total >= 50 and change_given:
        break

    try:
        amount = int(input("Insert coin: "))

        if amount not in [5, 10, 25]:
            raise ValueError

    except ValueError:
        print(f"Amount Due: 50")
        total = 0
        continue

    total += amount

    if total < 50:
        print(f"Amount Due: {50 - total}")
    else:
        print(f"Change Owed: {total - 50}")
        change_given = True  # Mark that we've given change
