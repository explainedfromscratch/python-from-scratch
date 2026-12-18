# Lesson 23: Booleans and Comparisons
# A comparison asks a yes or no question. The answer is a bool: True or False.

x = 7                     # ONE = stores a value
print(x == 7)             # TWO == asks "is x 7?"   -> True
print(x != 7)             # != asks "is it NOT 7?"  -> False
print(type(x == 7))       # <class 'bool'>

print(x > 5, x < 5)       # True False
print(x >= 7, x <= 6)     # True False

age = 20
is_adult = age >= 18      # store the answer
print(is_adult)           # True

# Strings compare letter by letter, and every CAPITAL comes before every small letter
print("apple" < "banana")           # True
print("Zebra" < "apple")            # True  ("Z" is 90, "a" is 97)
print("Zebra".lower() < "apple")    # False (compare both in small letters)

# Chained comparisons work like maths
print(1 < x < 10)         # True
print(1 < 15 < 10)        # False
