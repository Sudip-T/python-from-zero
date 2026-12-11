print(bool(0))          # False
print(bool(""))         # False
print(bool(None))       # False
print(bool(42))         # True
print(bool("0"))        # True   (a non-empty string)
print(bool("False"))    # True   (still a non-empty string)

print("py" in "python")        # True
print("x" in "python")         # False
print("x" not in "python")     # True
print("Py" in "python")        # False, case sensitive

import math
print(0.1 + 0.2 == 0.3)               # False
print(math.isclose(0.1 + 0.2, 0.3))   # True
