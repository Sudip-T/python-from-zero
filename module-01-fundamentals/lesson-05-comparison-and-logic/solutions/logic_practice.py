# Exercise 1
n = int(input("Enter a number: "))
print(1 <= n <= 100)

# Exercise 2
year = int(input("Enter a year: "))
is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
print(is_leap)   # 2024 True, 1900 False, 2000 True, 2023 False

# Exercise 3
print(not (5 > 3))        # False
print(5 > 3 and 2 > 4)    # False
print(5 > 3 or 2 > 4)     # True
print(bool("0"))          # True
print(bool([]))           # False

# Exercise 4
letter = input("Enter a letter: ").lower()
print(letter in "aeiou")
