def main():
    answer = input("What is the Answer to the Great Question of Life, the universe, and Everythin?")
    answer = answer.strip()
    answer_lower = answer.lower()

    if answer_lower == "42" or answer_lower == "forty-two" or answer_lower == "forty two":
        print("Yes")
    else:
        print("No")

if __name__ == "__main__":
    main()