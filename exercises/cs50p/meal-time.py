def convert(time_text):
    hours, minutes = time_text.split(":")
    return int(hours) + int(minutes) / 60


def main():
    time = convert(input("What is the time? "))

    if 7 <= time <= 8:
        print("Breakfast time")
    elif 12 <= time <= 13:
        print("Lunch time")
    elif 18 <= time <= 19:
        print("Dinner time")


if __name__ == "__main__":
    main()
