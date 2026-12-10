name = "Asha"
age = 25

print(f"My name is {name} and I am {age} years old.")
print(f"Next year I will be {age + 1}.")
print(f"{name.upper()} has {len(name)} letters.")

price = 1234.5678
print(f"Price: {price:.2f}")          # 1234.57
print(f"Big number: {1234567:,}")     # 1,234,567
print(f"Discount: {0.256:.1%}")       # 25.6%

print(f"{'Item':<10}{'Price':>8}")
print(f"{'Pen':<10}{12.5:>8.2f}")
