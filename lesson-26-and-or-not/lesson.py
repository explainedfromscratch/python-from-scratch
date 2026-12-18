# Lesson 26: and, or, not
# and needs BOTH sides True, or needs at least ONE side True, not flips True and False.

age = 25
print(age >= 18 and age <= 60)                  # True (both True)
day = "Sunday"
print(day == "Saturday" or day == "Sunday")     # True (one is enough)
raining = False
print(not raining)                              # True

# Order: not first, then and, then or
print(True or False and False)                  # True  (and is worked out first)
print((True or False) and False)                # False (brackets change it)

# Short-circuiting: Python stops as soon as it knows the answer
x = 0
print(x != 0 and 10 / x > 1)                    # False, and no ZeroDivisionError
print(x == 0 or 10 / x > 1)                     # True,  and no ZeroDivisionError

# Common mistake: write the full comparison on both sides
x = 5
if x == 1 or x == 2:                            # NOT: if x == 1 or 2:
    print("matched")
else:
    print("no match")
