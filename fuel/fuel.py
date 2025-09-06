def convert_to_percentage():
    while True:
        try:
            fraction = input("Fraction: ").strip()
            num, denom = map(int, fraction.split('/')) #map

            if denom == 0:
                continue  # reject division by zero

            if num > denom:
                continue

            percentage = (num / denom) * 100

            if percentage <= 25:
                 print("E")
                 break

            elif percentage > 76:
                 print("F")
                 break

            else:
                print(f"{round(percentage)}%")
                break

        except:
            continue



convert_to_percentage()
