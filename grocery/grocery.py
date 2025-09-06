from collections import Counter

fruits = []
try:
    while True:
        fruit = input()
        if fruit == "":
            break
        fruits.append(fruit)

except EOFError:
    counter = Counter(fruits)
    sorted_alpha = sorted(counter.items(), key=lambda x: x[0])

    counter_from_list = Counter(dict(sorted_alpha))
    for item, count in counter_from_list.items():
         print(f"{count} {item.upper()}")



