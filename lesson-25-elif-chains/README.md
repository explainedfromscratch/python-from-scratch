# Lesson 25: elif Chains (and the One-Line if)

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-25-elif-chains/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
A
C
adult
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
score = 95
if score >= 50:
    print("C")
elif score >= 70:
    print("B")
elif score >= 90:
    print("A")
```

<details><summary>Answer</summary>

```
C
```

</details>

**Predict 2**

```python
x = 10
if x > 5:
    print("more than 5")
elif x > 2:
    print("more than 2")
```

<details><summary>Answer</summary>

```
more than 5
```

</details>

**Predict 3**

```python
t = 25
print("hot" if t > 30 else "nice")
```

<details><summary>Answer</summary>

```
nice
```

</details>

**Predict 4**

```python
score = 95
if score >= 90:
    print("A")
if score >= 70:
    print("B")
if score >= 50:
    print("C")
```

<details><summary>Answer</summary>

```
A
B
C
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Grade calculator: 90+ is `A`, 70+ is `B`, 50+ is `C`, anything else is `F`. Use `score = 72`.

<details><summary>One possible answer</summary>

```python
score = 72
if score >= 90:
    print("A")
elif score >= 70:
    print("B")
elif score >= 50:
    print("C")
else:
    print("F")
```

Output:

```
B
```

</details>

### 2. 🟢 Easy

This gives 95 a `C`. Fix the order so it prints `A`.

Starting code:

```python
score = 95
if score >= 50:
    print("C")
elif score >= 70:
    print("B")
elif score >= 90:
    print("A")
```

<details><summary>One possible answer</summary>

```python
score = 95
if score >= 90:
    print("A")
elif score >= 70:
    print("B")
elif score >= 50:
    print("C")
```

Output:

```
A
```

</details>

### 3. 🟢 Easy

Use a one-line if to print `even` or `odd` for `n = 7`.

<details><summary>One possible answer</summary>

```python
n = 7
print("even" if n % 2 == 0 else "odd")
```

Output:

```
odd
```

</details>

### 4. 🟡 Medium

Ask for the temperature. Above 30 print `hot`, above 20 print `warm`, otherwise print `cool`.

<details><summary>One possible answer</summary>

```python
t = int(input("Temperature: "))
if t > 30:
    print("hot")
elif t > 20:
    print("warm")
else:
    print("cool")
```

_When it asks, type: `35`_

Output:

```
Temperature: 35
hot
```

</details>

### 5. 🟡 Medium

Traffic light: for `light = "yellow"` print `Stop` (red), `Slow down` (yellow), `Go` (green), or `Broken light`.

<details><summary>One possible answer</summary>

```python
light = "yellow"
if light == "red":
    print("Stop")
elif light == "yellow":
    print("Slow down")
elif light == "green":
    print("Go")
else:
    print("Broken light")
```

Output:

```
Slow down
```

</details>

### 6. 🟡 Medium

Ask for an age and use a one-line if to store `adult` or `minor`, then print it.

<details><summary>One possible answer</summary>

```python
age = int(input("Age? "))
status = "adult" if age >= 18 else "minor"
print(status)
```

_When it asks, type: `15`_

Output:

```
Age? 15
minor
```

</details>

### 7. 🔴 Challenge

Electricity bill: ask for units. Up to 100 costs 3 each, up to 200 costs 5 each, more costs 8 each. Print the bill.

<details><summary>One possible answer</summary>

```python
units = int(input("Units: "))
if units <= 100:
    rate = 3
elif units <= 200:
    rate = 5
else:
    rate = 8
print(units * rate)
```

_When it asks, type: `150`_

Output:

```
Units: 150
750
```

</details>

### 8. 🔴 Challenge

Ask for a whole number and print `positive`, `negative` or `zero`.

<details><summary>One possible answer</summary>

```python
n = int(input("Number: "))
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
```

_When it asks, type: `-4`_

Output:

```
Number: -4
negative
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
