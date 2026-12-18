# Lesson 27: Truthy and falsy values
# Every value counts as True, except a few empty or zero values, which count as False.

print(bool(0), bool(0.0), bool(""), bool(None), bool(False))   # the falsy values
print(bool(5), bool(-1), bool("a"), bool("0"), bool(" "))      # everything else is truthy
print(bool("False"))                                           # True: the text is not empty!

name = ""
if name:                  # short for: if name is not empty
    print(f"Hi {name}")
else:
    print("No name given")

# Meet None: "no value at all"
x = None
print(x, type(x))
print(x is None)          # check for None with "is", not ==

# Careful: 0 is falsy, so "if amount:" skips a real amount of 0
amount = 0
if amount is not None:
    print(f"Paid {amount}")
