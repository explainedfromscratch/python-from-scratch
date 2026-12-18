# Lesson 7: Why x = x + 1 works
# Python finishes the RIGHT side first, then moves the tag on the left.

x = 5
x = x + 1       # right side: 5 + 1 makes 6, then x moves to 6
print(x)

# Counting, the way every game keeps score:
score = 0
score = score + 10
score = score + 10
score = score + 10
print(score)

# The shortcut does exactly the same:
x += 1
print(x)

# Careful: on its own, x + 1 is calculated and thrown away.
x + 1
print(x)        # still 7
