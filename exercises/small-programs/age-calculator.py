from datetime import date

name = input("Enter your name: ")
age = int(input("Enter your age: "))
current_year = date.today().year
year_turning_100 = current_year + (100 - age)

print(f"{name}, you will turn 100 in {year_turning_100}.")
