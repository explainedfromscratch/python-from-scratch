# Lesson 21: f-strings

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-21-f-strings/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
Asha is 20
7 + 3 = 10
Hi ASHA!
3.14
1,234,567
98,765.43
x=5
{x}
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
x = 5
print(f"{x} squared is {x ** 2}")
```

<details><summary>Answer</summary>

```
5 squared is 25
```

</details>

**Predict 2**

```python
price = 3.14159
print(f"{price:.2f}")
```

<details><summary>Answer</summary>

```
3.14
```

</details>

**Predict 3**

```python
x = 5
print("{x}")
```

<details><summary>Answer</summary>

```
{x}
```

</details>

**Predict 4**

```python
a = 10
b = 4
print(f"{a // b=}")
```

<details><summary>Answer</summary>

```
a // b=2
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print a bill line: `item = "Pen"`, `qty = 3`, `price = 12.5`. Print `Pen: 3 x 12.50 = 37.50`.

<details><summary>One possible answer</summary>

```python
item = "Pen"
qty = 3
price = 12.5
print(f"{item}: {qty} x {price:.2f} = {qty * price:.2f}")
```

Output:

```
Pen: 3 x 12.50 = 37.50
```

</details>

### 2. 🟢 Easy

This prints `Hello {name}`. Fix it so it prints `Hello Asha`.

Starting code:

```python
name = "Asha"
print("Hello {name}")
```

<details><summary>One possible answer</summary>

```python
name = "Asha"
print(f"Hello {name}")
```

Output:

```
Hello Asha
```

</details>

### 3. 🟢 Easy

Rewrite with an f-string (same output): `print("I am " + str(age) + " years old")` with `age = 20`.

<details><summary>One possible answer</summary>

```python
age = 20
print(f"I am {age} years old")
```

Output:

```
I am 20 years old
```

</details>

### 4. 🟡 Medium

Print 10 divided by 3 with exactly 3 decimal places.

<details><summary>One possible answer</summary>

```python
print(f"{10 / 3:.3f}")
```

Output:

```
3.333
```

</details>

### 5. 🟡 Medium

A city has `people = 12442373` people. Print it with commas: `12,442,373 people`.

<details><summary>One possible answer</summary>

```python
people = 12442373
print(f"{people:,} people")
```

Output:

```
12,442,373 people
```

</details>

### 6. 🟡 Medium

Use `{...=}` to print both the name and value of `total = 3 * 7`.

<details><summary>One possible answer</summary>

```python
total = 3 * 7
print(f"{total=}")
```

Output:

```
total=21
```

</details>

### 7. 🔴 Challenge

Print a temperature line: `c = 36.6`. Show Celsius and Fahrenheit (`c * 9 / 5 + 32`), both with 1 decimal: `36.6 C = 97.9 F`.

<details><summary>One possible answer</summary>

```python
c = 36.6
print(f"{c:.1f} C = {c * 9 / 5 + 32:.1f} F")
```

Output:

```
36.6 C = 97.9 F
```

</details>

### 8. 🔴 Challenge

Print a price in rupees with commas and 2 decimals: `amount = 1499999.5` → `Rs 1,499,999.50`.

<details><summary>One possible answer</summary>

```python
amount = 1499999.5
print(f"Rs {amount:,.2f}")
```

Output:

```
Rs 1,499,999.50
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
