# Lesson 28 solutions. Try the tasks yourself first!

# Task 1 (Easy)
choice = input("Choice: ")
match choice:
    case "1":
        print("Starting...")
    case "2":
        print("Help: type 1 to start")
    case _:
        print("Sorry")

# Task 2 (Easy)
day = "Sat"
match day:
    case "Sat" | "Sun":
        print("weekend")
    case _:
        print("weekday")

# Task 3 (Easy)
cmd = "go"
match cmd:
    case "go":
        print("2")
    case _:
        print("1")

# Task 4 (Medium)
light = "green"
match light:
    case "red":
        print("Stop")
    case "yellow":
        print("Slow down")
    case "green":
        print("Go")
    case _:
        print("Broken light")

# Task 5 (Medium)
n = input("Number: ")
match n:
    case "1":
        print("one")
    case "2":
        print("two")
    case "3":
        print("three")
    case _:
        print("too big")

# Task 6 (Medium)
cmd = "stop"
match cmd:
    case "go":
        print("going")
    case "stop" | "halt":
        print("stopping")
    case _:
        print("unknown")

# Task 7 (Challenge)
a = float(input("First: "))
op = input("Operator: ")
b = float(input("Second: "))
match op:
    case "+":
        print(a + b)
    case "-":
        print(a - b)
    case "*":
        print(a * b)
    case "/":
        print(a / b)
    case _:
        print("Unknown operator")

# Task 8 (Challenge)
month = int(input("Month: "))
match month:
    case 12 | 1 | 2:
        print("winter")
    case 3 | 4 | 5:
        print("spring")
    case 6 | 7 | 8:
        print("summer")
    case 9 | 10 | 11:
        print("autumn")
    case _:
        print("not a month")
