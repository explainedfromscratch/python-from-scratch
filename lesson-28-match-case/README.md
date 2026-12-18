# Lesson 28: match-case

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-28-match-case/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
stopping
weekend
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
cmd = "stop"
match cmd:
    case "go":
        print("going")
    case "stop" | "halt":
        print("stopping")
    case _:
        print("unknown")
```

<details><summary>Answer</summary>

```
stopping
```

</details>

**Predict 2**

```python
cmd = "jump"
match cmd:
    case "go":
        print("going")
    case _:
        print("unknown")
```

<details><summary>Answer</summary>

```
unknown
```

</details>

**Predict 3**

```python
cmd = "dance"
match cmd:
    case "go":
        print("going")
    case other:
        print(f"unknown: {other}")
```

<details><summary>Answer</summary>

```
unknown: dance
```

</details>

**Predict 4**

```python
day = 6
match day:
    case 6 | 7:
        print("weekend")
    case _:
        print("weekday")
```

<details><summary>Answer</summary>

```
weekend
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

A menu: ask for a choice. `1` prints `Starting...`, `2` prints `Help: type 1 to start`, anything else prints `Sorry`.

<details><summary>One possible answer</summary>

```python
choice = input("Choice: ")
match choice:
    case "1":
        print("Starting...")
    case "2":
        print("Help: type 1 to start")
    case _:
        print("Sorry")
```

_When it asks, type: `1`_

Output:

```
Choice: 1
Starting...
```

</details>

### 2. 🟢 Easy

For `day = "Sat"`, print `weekend` for `Sat` or `Sun`, otherwise `weekday`. Use `|`.

<details><summary>One possible answer</summary>

```python
day = "Sat"
match day:
    case "Sat" | "Sun":
        print("weekend")
    case _:
        print("weekday")
```

Output:

```
weekend
```

</details>

### 3. 🟢 Easy

This stops with a SyntaxError. Fix it so it prints `2`.

Starting code:

```python
cmd = "go"
match cmd:
    case anything:
        print("1")
    case "go":
        print("2")
```

<details><summary>One possible answer</summary>

```python
cmd = "go"
match cmd:
    case "go":
        print("2")
    case _:
        print("1")
```

Output:

```
2
```

</details>

### 4. 🟡 Medium

Traffic light with match: for `light = "green"` print `Stop`, `Slow down`, `Go` or `Broken light`.

<details><summary>One possible answer</summary>

```python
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
```

Output:

```
Go
```

</details>

### 5. 🟡 Medium

Ask for a number from 1 to 3 and print it as a word (`one`, `two`, `three`), or `too big` for anything else.

<details><summary>One possible answer</summary>

```python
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
```

_When it asks, type: `3`_

Output:

```
Number: 3
three
```

</details>

### 6. 🟡 Medium

Rewrite this elif chain with match (same output).

Starting code:

```python
cmd = "stop"
if cmd == "go":
    print("going")
elif cmd == "stop" or cmd == "halt":
    print("stopping")
else:
    print("unknown")
```

<details><summary>One possible answer</summary>

```python
cmd = "stop"
match cmd:
    case "go":
        print("going")
    case "stop" | "halt":
        print("stopping")
    case _:
        print("unknown")
```

Output:

```
stopping
```

</details>

### 7. 🔴 Challenge

Calculator: ask for a number, an operator (`+ - * /`) and another number. Use match on the operator, and print `Unknown operator` for anything else.

<details><summary>One possible answer</summary>

```python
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
```

_When it asks, type: `6`, then `*`, then `7`_

Output:

```
First: 6
Operator: *
Second: 7
42.0
```

</details>

### 8. 🔴 Challenge

Ask for a month number (1 to 12) and print the season: 12, 1, 2 `winter`; 3, 4, 5 `spring`; 6, 7, 8 `summer`; 9, 10, 11 `autumn`; anything else `not a month`.

<details><summary>One possible answer</summary>

```python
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
```

_When it asks, type: `7`_

Output:

```
Month: 7
summer
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
