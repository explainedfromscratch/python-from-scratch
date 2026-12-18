# Lesson 21: f-strings
# Put f before the quotes, and every {...} becomes the value inside it.

name = "Asha"
age = 20
print(f"{name} is {age}")              # Asha is 20 (no + and no str() needed)

a = 7
b = 3
print(f"{a} + {b} = {a + b}")          # any expression works inside { }
print(f"Hi {name.upper()}!")           # methods too

price = 3.14159
print(f"{price:.2f}")                  # 3.14 (2 decimal places)
print(f"{1234567:,}")                  # 1,234,567 (thousands separators)
print(f"{98765.4321:,.2f}")            # 98,765.43
x = 5
print(f"{x=}")                         # x=5 (handy for finding bugs)

# Forget the f and the braces are printed as they are:
print("{x}")                           # {x}
