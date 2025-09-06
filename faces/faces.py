smiling_face = '\U0001F642'
frowning_face = '\U0001F641'
container = input()

# it does not matter "replace" going to replace those emoji from the sentence
print(container.replace(":)", smiling_face).replace(":(", frowning_face))
