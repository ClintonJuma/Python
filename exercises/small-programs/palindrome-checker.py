word = input("Enter a word or phrase: ").strip().lower()
normalised = "".join(character for character in word if character.isalnum())

if normalised == normalised[::-1]:
    print("The text is a palindrome.")
else:
    print("The text is not a palindrome.")
