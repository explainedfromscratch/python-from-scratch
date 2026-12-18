# Lesson 24: if and else
# if runs its indented block only when the condition is True.

x = 3
if x > 5:                 # the colon says: a block comes next
    print("big")          # pushed in 4 spaces = inside the block (skipped here)
print("done")             # back at the left edge = always runs

mark = 42
if mark >= 40:
    print("pass")
else:                     # the other path: exactly one of the two blocks runs
    print("fail")

x = 10
if x > 5:
    print("big")
    print("really big")   # also inside
print("always runs")

if x > 100:
    pass                  # a block can't be empty: pass means "do nothing"
