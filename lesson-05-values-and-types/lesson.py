# Lesson 5: Values and Types
# Every value is an object, and every object has a type.

print(type(7))          # int:   whole numbers
print(type(7.0))        # float: numbers with a decimal point
print(type("7"))        # str:   text, inside quotes
print(type(True))       # bool:  True or False (capital letters!)

print(10 / 2)           # / always gives a float -> 5.0

print(7 + 7)            # int + int adds    -> 14
print("7" + "7")        # str + str joins   -> 77

print(type(None))       # None means "no value"

# Remove a # to see each error:
# print("7" + 7)        # TypeError: text + number
# print(true)           # NameError: it's True, not true
