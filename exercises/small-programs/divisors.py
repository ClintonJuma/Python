number = int(input("Enter a number to divide: "))
divisors = [candidate for candidate in range(1, number + 1) if number % candidate == 0]
print(divisors)
