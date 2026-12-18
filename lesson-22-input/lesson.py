# Lesson 22: input()
# input() shows a prompt, waits for the user to type, and ALWAYS gives back a string.

name = input("Name? ")
print(f"Hi {name}!")

age = int(input("Age? "))       # convert to a number before doing maths
print(age + 1)

a = int(input("First: "))
b = int(input("Second: "))
print(a + b)

# Without int(), "5" * 3 is "555", and "20" + 1 is a TypeError.
# If the user types letters, int() gives a ValueError (lesson 62 shows how to catch it).
