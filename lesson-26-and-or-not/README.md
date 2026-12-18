# Lesson 26: and, or, not

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-26-and-or-not/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
True
True
True
True
False
False
True
no match
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(True or False and False)
```

<details><summary>Answer</summary>

```
True
```

</details>

**Predict 2**

```python
x = 0
print(x != 0 and 10 / x > 1)
```

<details><summary>Answer</summary>

```
False
```

</details>

**Predict 3**

```python
x = 0
print(x == 0 or 10 / x > 1)
```

<details><summary>Answer</summary>

```
True
```

</details>

**Predict 4**

```python
x = 5
if x == 1 or 2:
    print("matched")
```

<details><summary>Answer</summary>

```
matched
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Use `and` to check whether `age = 25` is between 18 and 60 (both included).

<details><summary>One possible answer</summary>

```python
age = 25
print(age >= 18 and age <= 60)
```

Output:

```
True
```

</details>

### 2. 🟢 Easy

Use `or` to check whether `day = "Sunday"` is a weekend day.

<details><summary>One possible answer</summary>

```python
day = "Sunday"
print(day == "Saturday" or day == "Sunday")
```

Output:

```
True
```

</details>

### 3. 🟢 Easy

This prints `matched` even though x is 5. Fix it so it prints `no match`.

Starting code:

```python
x = 5
if x == 1 or 2:
    print("matched")
else:
    print("no match")
```

<details><summary>One possible answer</summary>

```python
x = 5
if x == 1 or x == 2:
    print("matched")
else:
    print("no match")
```

Output:

```
no match
```

</details>

### 4. 🟡 Medium

Ask for a username and password. Print `Welcome` only if they are `asha` AND `python123`, else `Try again`.

<details><summary>One possible answer</summary>

```python
user = input("Username: ")
password = input("Password: ")
if user == "asha" and password == "python123":
    print("Welcome")
else:
    print("Try again")
```

_When it asks, type: `asha`, then `python123`_

Output:

```
Username: asha
Password: python123
Welcome
```

</details>

### 5. 🟡 Medium

With `is_raining = False`, use `not` to print `No umbrella needed` when it is not raining.

<details><summary>One possible answer</summary>

```python
is_raining = False
if not is_raining:
    print("No umbrella needed")
```

Output:

```
No umbrella needed
```

</details>

### 6. 🟡 Medium

Ticket prices: ask for an age and whether they are a student (yes/no). Under 12, 65 or over, or a student pays `Half price`, everyone else `Full price`.

<details><summary>One possible answer</summary>

```python
age = int(input("Age? "))
student = input("Student (yes/no)? ") == "yes"
if age < 12 or age >= 65 or student:
    print("Half price")
else:
    print("Full price")
```

_When it asks, type: `30`, then `yes`_

Output:

```
Age? 30
Student (yes/no)? yes
Half price
```

</details>

### 7. 🔴 Challenge

Add brackets to `print(True or False and False)` so that it prints `False`.

<details><summary>One possible answer</summary>

```python
print((True or False) and False)
```

Output:

```
False
```

</details>

### 8. 🔴 Challenge

Leap year: a year is a leap year if it divides by 4 and not by 100, or if it divides by 400. Ask for a year and print `leap year` or `not a leap year`.

<details><summary>One possible answer</summary>

```python
year = int(input("Year: "))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("leap year")
else:
    print("not a leap year")
```

_When it asks, type: `1900`_

Output:

```
Year: 1900
not a leap year
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
