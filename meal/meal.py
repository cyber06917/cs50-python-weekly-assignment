import datetime

def main():
    # String representation of the time
    time_str = input("What time is it? ")

    convert(time_str)

    # Define the format of the time string
    time_format = "%H:%M"

    time_obj = datetime.datetime.strptime(time_str, time_format)

    # Define meal time ranges
    breakfast_time = datetime.time(7, 0)
    lunch_time = datetime.time(12, 0)
    dinner_time = datetime.time(18, 0)

    # Determine which meal to have based on the current time
    if breakfast_time <= time_obj.time() <= datetime.time(8, 0):
        meal = "breakfast time"
    elif lunch_time <= time_obj.time() <= datetime.time(13, 0):
        meal = "lunch time"
    elif dinner_time <= time_obj.time() <= datetime.time(19, 0):
        meal = "dinner time"
    else:
        meal = ""  # Not within range
    print(meal)


def convert(time):
    h,m=time.split(':')
    time=float(h)+(float(m)/60)
    return(time)

if __name__ == "__main__":
    main()
