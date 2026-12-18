# Lesson 12: Operator precedence (the order Python does maths in)
# 1. ( )   2. **   3. * / // %   4. + -     same level: left to right

print(2 + 3 * 4)        # 14  (3 * 4 first)
print((2 + 3) * 4)      # 20  (brackets first)
print(10 - 4 - 3)       # 3   (left to right)
print(-2 ** 2)          # -4  (** before the minus sign)
print((-2) ** 2)        # 4
print(10 + 20 / 2)      # 20.0

marks = (80 + 90 + 70) / 3    # brackets around the sum!
print(marks)                  # 80.0
