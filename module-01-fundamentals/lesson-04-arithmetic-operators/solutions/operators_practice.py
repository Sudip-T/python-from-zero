# Exercise 1
seconds = 5000
hours = seconds // 3600
minutes = (seconds % 3600) // 60
secs = seconds % 60
print(f"{hours}h {minutes}m {secs}s")   # 1h 23m 20s

# Exercise 2
total = float(input("Total bill: "))
people = int(input("Number of people: "))
tip = float(input("Tip percentage: "))
per_person = total * (1 + tip / 100) / people
print(f"Each person pays: {per_person:.2f}")   # 1200, 4, 10 -> 330.00

# Exercise 3
print(2 + 3 * 4 ** 2)        # 50
print((2 + 3) * 4 ** 2)      # 80
print(17 % 5 + 17 // 5)      # 5

# Exercise 4
number = int(input("Enter a number: "))
print(number % 2)            # 0 means even, 1 means odd
