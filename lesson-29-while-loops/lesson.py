# Lesson 29: while loops
# A while loop checks its condition before every round,
# and keeps running the block as long as the condition is True.

n = 3
while n > 0:
    print(n)
    n -= 1            # this update is what makes the loop end
print("Liftoff!")

n = 1
while n < 20:
    n = n * 2
print(n)              # 32

# Forget the update and the loop never ends.
# If a program gets stuck, press Ctrl + C to stop it.
