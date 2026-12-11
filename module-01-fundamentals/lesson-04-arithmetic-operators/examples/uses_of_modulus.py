# Even or odd
print(10 % 2)   # 0 means even
print(7 % 2)    # 1 means odd

# Convert seconds to hours, minutes, seconds
seconds = 3725
hours = seconds // 3600
minutes = (seconds % 3600) // 60
secs = seconds % 60
print(f"{hours}h {minutes}m {secs}s")   # 1h 2m 5s

# Last digit of a number
number = 2584
print(number % 10)   # 4
