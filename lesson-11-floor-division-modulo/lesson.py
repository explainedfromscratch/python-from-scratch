# Lesson 11: Floor division (//) and modulo (%)

print(17 / 5)       # 3.4  normal division
print(17 // 5)      # 3    how many WHOLE times 5 fits into 17
print(17 % 5)       # 2    what is LEFT OVER

print(8 % 2)        # 0 -> 8 is even
print(7 % 2)        # 1 -> 7 is odd

minutes = 135
print(minutes // 60, "hours")     # 2 hours
print(minutes % 60, "minutes")    # 15 minutes

print(-7 // 2)      # -4  (// always rounds DOWN, -3.5 -> -4)

# Dividing by zero is an error. Remove the # to see it:
# print(10 % 0)
