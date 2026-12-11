s = "Python"
print(s[1:4])     # yth
print(s[:2])      # Py
print(s[2:])      # thon
print(s[:])       # Python
print(s[-3:])     # hon
print(s[::2])     # Pto
print(s[1::2])    # yhn
print(s[::-1])    # nohtyP
print(s[2:100])   # thon, slices never raise an error

s = "J" + s[1:]   # strings can't be changed, but you can build a new one
print(s)          # Jython

first = "Asha"
last = "Kumar"
print(first + " " + last)   # Asha Kumar
print("-" * 20)             # a divider line
print("ha" * 3)             # hahaha
