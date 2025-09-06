import re


def main():
    print(count(input("Text: ")))


def count(s):

    # Exact word, case-insensitive
    matches = re.findall(r"(?i)\b(um)\b", s)
    return len(matches)



if __name__ == "__main__":
    main()
