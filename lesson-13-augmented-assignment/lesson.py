# Lesson 13: Augmented assignment
# score += 5  is short for  score = score + 5

score = 10
score += 5          # 15
print(score)

x = 10
x += 5              # 15
x -= 3              # 12
x *= 2              # 24
x /= 4              # 6.0  (/= gives a float, like /)
x //= 4             # 1.0
print(x)

likes = 0           # a counter
likes += 1
likes += 1
likes += 1
print(likes)        # 3

# Python has no x++ or x--. Remove the # to see the SyntaxError:
# likes++
