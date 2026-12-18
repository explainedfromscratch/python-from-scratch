# Lesson 6: Variables are name tags, not boxes
# name = value  points the name at the value.

age = 25
print(age)      # Python follows the age tag to 25

age = 26        # moves the tag to a new object, 26
print(age)

# The puzzle:
a = 10
b = a           # b points at the SAME object as a (nothing is copied)
a = 20          # moves only the a tag
print(b)        # still 10

# Using a name before creating it is an error. Remove the # to see it:
# print(score)
