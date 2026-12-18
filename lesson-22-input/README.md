# Lesson 22: input(): Getting Data From the User

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-22-input/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

_When it asks, type: `Asha`, then `20`, then `7`, then `5`_

```
Name? Asha
Hi Asha!
Age? 20
21
First: 7
Second: 5
12
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
n = input("Number: ")
print(n * 3)
```

_When it asks, type: `5`_

<details><summary>Answer</summary>

```
Number: 5
555
```

</details>

**Predict 2**

```python
x = input("Number: ")
print(x + x)
```

_When it asks, type: `7`_

<details><summary>Answer</summary>

```
Number: 7
77
```

</details>

**Predict 3**

```python
x = input()
print(type(x))
```

_When it asks, type: `42`_

<details><summary>Answer</summary>

```
42
<class 'str'>
```

</details>

**Predict 4**

```python
n = int(input("Number: "))
print(n * 3)
```

_When it asks, type: `5`_

<details><summary>Answer</summary>

```
Number: 5
15
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Ask for two numbers and print their sum.

<details><summary>One possible answer</summary>

```python
a = int(input("First: "))
b = int(input("Second: "))
print(a + b)
```

_When it asks, type: `7`, then `5`_

Output:

```
First: 7
Second: 5
12
```

</details>

### 2. 🟢 Easy

Ask for the user's name and print `Hello, <name>!`.

<details><summary>One possible answer</summary>

```python
name = input("Name? ")
print(f"Hello, {name}!")
```

_When it asks, type: `Asha`_

Output:

```
Name? Asha
Hello, Asha!
```

</details>

### 3. 🟢 Easy

This prints `555` when you type 5. Fix it so it prints `15`.

Starting code:

```python
n = input("Number: ")
print(n * 3)
```

<details><summary>One possible answer</summary>

```python
n = int(input("Number: "))
print(n * 3)
```

_When it asks, type: `5`_

Output:

```
Number: 5
15
```

</details>

### 4. 🟡 Medium

Ask for a price with decimals (like 99.5) and print it with 18% tax, rounded to 2 places.

<details><summary>One possible answer</summary>

```python
price = float(input("Price: "))
print(round(price * 1.18, 2))
```

_When it asks, type: `99.5`_

Output:

```
Price: 99.5
117.41
```

</details>

### 5. 🟡 Medium

Ask for the user's birth year and print how old they turn in 2027.

<details><summary>One possible answer</summary>

```python
year = int(input("Birth year: "))
print(2027 - year)
```

_When it asks, type: `2006`_

Output:

```
Birth year: 2006
21
```

</details>

### 6. 🟡 Medium

Ask for a name and clean it: remove extra spaces and fix the capitals before greeting.

<details><summary>One possible answer</summary>

```python
name = input("Name? ").strip().title()
print(f"Hi {name}!")
```

_When it asks, type: `  aSHA  `_

Output:

```
Name?   aSHA  
Hi Asha!
```

</details>

### 7. 🔴 Challenge

Ask for a number of minutes and print it as hours and minutes, like `135` → `2 h 15 min`.

<details><summary>One possible answer</summary>

```python
mins = int(input("Minutes: "))
print(f"{mins // 60} h {mins % 60} min")
```

_When it asks, type: `135`_

Output:

```
Minutes: 135
2 h 15 min
```

</details>

### 8. 🔴 Challenge

Ask for a word and print it reversed and in capitals.

<details><summary>One possible answer</summary>

```python
word = input("Word: ")
print(word[::-1].upper())
```

_When it asks, type: `python`_

Output:

```
Word: python
NOHTYP
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
