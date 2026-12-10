# Exercise 1: write the type you expect for each value as a comment first,
# then run the file and check your guesses.
# (Don't worry about the loop yet. Just run it and read the output.)

values = [42, 3.14, "hello", True, None, "42", 7.0, -5, "", 1e3]

for v in values:
    print(repr(v), type(v).__name__)

# Exercise 2: predict the output of each line, then run it.
print(10 / 2)
print("3" + "4")
print(True + True)
print(type(None))

# Exercise 3: this line fails. Fix it in two different ways.
print("Age: " + 25)
