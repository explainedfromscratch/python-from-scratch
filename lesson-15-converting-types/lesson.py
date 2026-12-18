# Lesson 15: Converting types
# int(), float(), str() and bool() each make a NEW value of their type.

print("10" + "5", int("10") + int("5"))   # 105 15
print(int("42") + 1)        # 43
print(int(3.99))            # 3   int() cuts off decimals, it does not round
print(round(3.99))          # 4
print(float("3.5"))         # 3.5
print(float(7))             # 7.0
age = 20
print("I am " + str(age))   # I am 20
print(bool(0), bool(5), bool(""), bool("hi"))   # False True False True

# int() only reads whole-number text. Remove the # to see the ValueError:
# print(int("3.5"))
print(int(float("3.5")))    # 3
