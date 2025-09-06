import re

def is_valid_plate(plate):
    # Rule 1: All vanity plates must start with at least two letters
    if len(plate) >= 2 and plate[0].isalpha() and plate[1].isalpha():
        # Rule 2: Plate length must be between 2 and 6 characters
        if 2 <= len(plate) <= 6:
            # Rule 3: Only alphanumeric characters
            if plate.isalnum():
                # Rule 4: Digits, if any, must come at the end
                for i in range(len(plate)):
                    if plate[i].isdigit():
                        # First digit can't be '0'
                        if plate[i] == '0':
                            return False
                        # Digits must start here and continue to the end
                        if not plate[i:].isdigit():
                            return False
                        break
                return True
    return False

def main():
    plate = input("Plate: ")
    if is_valid_plate(plate):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()
