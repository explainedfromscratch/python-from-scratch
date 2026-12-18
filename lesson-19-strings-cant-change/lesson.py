# Lesson 19: Strings can't be changed
# A string never changes. Every change makes a NEW string.
# Methods like upper() give back a new string: save it, or it is thrown away.

name = "python"
name.upper()            # makes "PYTHON"... and nothing keeps it
print(name)             # python

name = name.upper()     # point the name at the new string
print(name)             # PYTHON

s = "cat"
t = s
s = s + "s"             # a new string "cats"; only s moves
print(t, s)             # cat cats

# You cannot change one letter. Remove the # to see the TypeError:
# s[0] = "b"
s = "b" + s[1:]         # build a new string instead
print(s)                # bats

first = "asha"
first = first[0].upper() + first[1:]
print(first)            # Asha
