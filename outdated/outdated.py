from datetime import datetime

accepted_formats = ["%m/%d/%Y", "%B %d, %Y"]

while True:
    user_input = input("Date: ").strip()
    for fmt in accepted_formats:
        try:
            date_obj = datetime.strptime(user_input, fmt)
            print(date_obj.strftime("%Y-%m-%d"))
            break  # Successfully parsed, break out of for-loop
        except Exception:
            continue
    else:
        # Runs if no break occurred in the for-loop
        continue
    break

