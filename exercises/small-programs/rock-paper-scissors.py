choices = {"rock", "paper", "scissors"}
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

first = input("Player 1, choose rock, paper or scissors: ").strip().lower()
second = input("Player 2, choose rock, paper or scissors: ").strip().lower()

if first not in choices or second not in choices:
    print("Invalid choice.")
elif first == second:
    print("It's a tie.")
elif beats[first] == second:
    print("Player 1 wins.")
else:
    print("Player 2 wins.")
