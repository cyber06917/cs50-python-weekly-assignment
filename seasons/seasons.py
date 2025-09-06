import datetime
import inflect, re, sys

i = inflect.engine()

# Complete logic
def validate_dob_format(dob):
    # Regex pattern for YYYY-MM-DD format
    pattern = r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$"
    if re.match(pattern, dob):
        current_date = datetime.date.today()
        date_of_birth = dob.split('-')
        year, month, day =  map(int, date_of_birth)
        birth_date = datetime.date(year, month, day)
        time_difference = current_date - birth_date
        total_time_in_minutes = time_difference.days * 24 * 60
        convert_to_word = i.number_to_words(total_time_in_minutes).capitalize()
        without_and = convert_to_word.replace(' and', '')
        return f"{without_and} minutes"
    else:
        return "Invalid date"

def main():
    # User input
    dob = input("Date of Birth: ").strip()

    if validate_dob_format(dob) == "Invalid date":
        sys.exit(1)

    print(validate_dob_format(dob))


if __name__ == "__main__":
    main()
