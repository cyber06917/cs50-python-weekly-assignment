import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):

        # \b -> It just sets boundry
        #"the cat is here" → ✅ matches "cat"
        #"the cats" → ❌ does NOT match (no boundary after t)


        # ? -> Just make sure if there is no value that suppose to be there rather putting default value it will put nothing just blank
        # (?: value | value) -> it will not store returned value to return use (value|value)
        # (?: value ./) -> can be used for grouping only without any return value
        # ^ start and $ end anchor

        pattern = re.compile(r'^(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]\d?|0)\.){3}(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]\d?|0)$')

        if pattern.match(ip):
            return True
        else:
            return False



if __name__ == "__main__":
    main()
