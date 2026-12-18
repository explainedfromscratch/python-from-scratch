# Lesson 14: Why 0.1 + 0.2 Isn't 0.3

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-14-floating-point/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
0.30000000000000004
0.3333333333333333
0.3
3.14
2 4
False
True
49.98
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(0.1 + 0.2)
```

<details><summary>Answer</summary>

```
0.30000000000000004
```

</details>

**Predict 2**

```python
print(round(2.5), round(3.5))
```

<details><summary>Answer</summary>

```
2 4
```

</details>

**Predict 3**

```python
print(round(3.14159, 2))
```

<details><summary>Answer</summary>

```
3.14
```

</details>

**Predict 4**

```python
print(0.5 + 0.25 == 0.75)
```

<details><summary>Answer</summary>

```
True
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print `0.1 + 0.2` rounded to 2 decimal places.

<details><summary>One possible answer</summary>

```python
print(round(0.1 + 0.2, 2))
```

Output:

```
0.3
```

</details>

### 2. 🟢 Easy

Round 7.856 to 1 decimal place.

<details><summary>One possible answer</summary>

```python
print(round(7.856, 1))
```

Output:

```
7.9
```

</details>

### 3. 🟢 Easy

Print `1 / 3` rounded to 3 decimal places.

<details><summary>One possible answer</summary>

```python
print(round(1 / 3, 3))
```

Output:

```
0.333
```

</details>

### 4. 🟡 Medium

This prints False. Use `round()` so the comparison prints True.

Starting code:

```python
print(0.1 + 0.2 == 0.3)
```

<details><summary>One possible answer</summary>

```python
print(round(0.1 + 0.2, 2) == 0.3)
```

Output:

```
True
```

</details>

### 5. 🟡 Medium

Predict, then check: `round(0.5)`, `round(1.5)` and `round(2.5)`.

<details><summary>One possible answer</summary>

```python
print(round(0.5), round(1.5), round(2.5))
```

Output:

```
0 2 2
```

</details>

### 6. 🟡 Medium

Two items cost 1999 and 2999 paise. Store the total in paise, print it, then print it in rupees.

<details><summary>One possible answer</summary>

```python
total = 1999 + 2999
print(total)
print(total / 100)
```

Output:

```
4998
49.98
```

</details>

### 7. 🔴 Challenge

Start `total = 0` and add 0.1 to it ten times with `+=`. Print `total`, then print it rounded to 2 places.

<details><summary>One possible answer</summary>

```python
total = 0
total += 0.1
total += 0.1
total += 0.1
total += 0.1
total += 0.1
total += 0.1
total += 0.1
total += 0.1
total += 0.1
total += 0.1
print(total)
print(round(total, 2))
```

Output:

```
0.9999999999999999
1.0
```

</details>

### 8. 🔴 Challenge

A price of 199.99 gets 18% tax (`price * 18 / 100`). Print the final price rounded to 2 decimal places.

<details><summary>One possible answer</summary>

```python
price = 199.99
tax = price * 18 / 100
print(round(price + tax, 2))
```

Output:

```
235.99
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
