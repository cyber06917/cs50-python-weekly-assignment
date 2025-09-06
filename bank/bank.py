def determine_payment(sentence):
    sentence = sentence.strip().lower()
    if sentence.startswith("h") and not sentence.startswith("hello"):
        print("$20")
    elif sentence.startswith("h") and sentence.startswith("hello"):
        print("$0")
    else:
        print("$100")


user_input = input("Greeting: ")
determine_payment(user_input)
