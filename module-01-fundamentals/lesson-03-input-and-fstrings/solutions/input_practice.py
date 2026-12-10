# Exercise 1
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello {name}! Next year you will be {age + 1}.")

# Exercise 2
price = float(input("Price of one item: "))
quantity = int(input("Quantity: "))
total = price * quantity
print(f"Total: {total:.2f}")

# Exercise 3 (challenge)
m1 = float(input("Mark 1: "))
m2 = float(input("Mark 2: "))
m3 = float(input("Mark 3: "))
average = (m1 + m2 + m3) / 3
print(f"Average: {average:.1f}")
