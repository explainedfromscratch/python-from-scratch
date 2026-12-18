# Lesson 8: Naming variables
# Rules: letters, digits and _ ; never start with a digit ; never a keyword.

user_name = "Asha"      # snake_case: lowercase words joined by _
score2 = 90             # a digit is fine after a letter
_temp = 1               # may start with an underscore
print(user_name, score2, _temp)

age = 20
Age = 30                # case sensitive: a different tag!
print(age, Age)

# Each of these is an error. Remove a # to see it:
# 2nd_place = "Asha"    # starts with a digit
# my name = "Asha"      # space
# my-age = 20           # hyphen (Python reads my - age)
# class = 5             # keyword

# Never reuse built-in names like print, list, str, type, input:
# print = 5             # after this, print("hi") breaks!
