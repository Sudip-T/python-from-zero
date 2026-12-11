age = 25
has_id = True

print(age >= 18 and has_id)     # True   both must be True
print(age < 18 or has_id)       # True   at least one is True
print(not has_id)               # False  flips the value

x = 7
print(1 < x < 10)               # True   a chained comparison
