# Lesson 14: Floating point
# Floats are stored in binary, so most decimals are very close, but not exact.

print(0.1 + 0.2)                   # 0.30000000000000004
print(1 / 3)                       # 0.3333333333333333

print(round(0.1 + 0.2, 2))         # 0.3   round(value, decimal places)
print(round(3.14159, 2))           # 3.14

print(round(2.5), round(3.5))      # 2 4   halfway -> nearest EVEN number

print(0.1 + 0.2 == 0.3)            # False  (== asks: are these equal?)
print(round(0.1 + 0.2, 2) == 0.3)  # True

# Money tip: keep money in whole paise (int), divide by 100 only to show it
paise = 1999 + 2999
print(paise / 100)                 # 49.98
