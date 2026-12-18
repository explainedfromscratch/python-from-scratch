# Lesson 25: elif chains and the one-line if
# Python checks an elif chain from top to bottom and runs ONLY the first block whose condition is True.

score = 95
if score >= 90:           # strictest check first!
    print("A")
elif score >= 70:         # elif = "else if"
    print("B")
elif score >= 50:
    print("C")
else:                     # optional: runs when nothing above matched
    print("F")

# Wrong order: 95 >= 50 is True first, so this prints C (no error, just a wrong answer)
if score >= 50:
    print("C")
elif score >= 90:
    print("A")

# The one-line if: value_if_true if condition else value_if_false
age = 20
status = "adult" if age >= 18 else "minor"
print(status)
