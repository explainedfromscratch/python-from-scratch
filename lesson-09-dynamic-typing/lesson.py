# Lesson 9: Dynamic typing
# A name has no type. The OBJECT it points at has the type.

x = 5
print(x, type(x))
x = "five"              # same name, now pointing at a str
print(x, type(x))
x = 5.0
print(x, type(x))

print(3 + 4)            # int + int   -> int
print(3 + 4.0)          # int + float -> float

x = 10
x = x / 2               # / gives a float, so x changes type
print(x, type(x))

# Looks like a number, but it's text. Remove the # to see the TypeError:
# age = "20"
# print(age + 1)
