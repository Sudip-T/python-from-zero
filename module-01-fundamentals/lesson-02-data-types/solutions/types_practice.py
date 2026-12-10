# Exercise 1 answers:
# 42 int | 3.14 float | "hello" str | True bool | None NoneType
# "42" str | 7.0 float | -5 int | "" str | 1e3 float (it is 1000.0)
values = [42, 3.14, "hello", True, None, "42", 7.0, -5, "", 1e3]

for v in values:
    print(repr(v), type(v).__name__)

# Exercise 2 answers
print(10 / 2)          # 5.0
print("3" + "4")       # 34
print(True + True)     # 2
print(type(None))      # <class 'NoneType'>

# Exercise 3: two ways to fix it
print("Age: " + str(25))   # convert the number to text
print("Age:", 25)          # let print() handle it
