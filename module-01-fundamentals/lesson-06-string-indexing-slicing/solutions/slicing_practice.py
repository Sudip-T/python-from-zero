# Exercise 1
word = input("Enter a word: ")
print(word[0], word[-1])

# Exercise 2
print(word[::-1])

# Exercise 3
word = input("Enter a word: ").lower()
print(word == word[::-1])   # madam -> True, python -> False

# Exercise 4
date = "15-01-2025"
day = date[:2]       # 15
month = date[3:5]    # 01
year = date[-4:]     # 2025
print(day, month, year)

# Exercise 5 (challenge)
print("abcdefgh"[1::2])   # bdfh
