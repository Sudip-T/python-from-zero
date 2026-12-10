# int: whole numbers
count = 42
big = 1_000_000          # underscores make big numbers easier to read
print(type(count), big)
print(2 ** 100)          # Python integers have no size limit

# float: numbers with a decimal point
price = 19.99
print(type(price))
print(0.1 + 0.2)               # 0.30000000000000004
print(round(0.1 + 0.2, 2))     # 0.3

# str: text
greeting = "hello"
print(type(greeting))
print(5 + 5, "5" + "5")        # 10 55

# bool: True or False
is_open = True
print(type(is_open), True + True)

# None: no value yet
result = None
print(type(result))
