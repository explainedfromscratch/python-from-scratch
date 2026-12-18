# Lesson 12: Operator Precedence

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-12-operator-precedence/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
14
20
3
-4
4
20.0
80.0
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(10 + 20 / 2)
```

<details><summary>Answer</summary>

```
20.0
```

</details>

**Predict 2**

```python
print(2 * 3 ** 2)
```

<details><summary>Answer</summary>

```
18
```

</details>

**Predict 3**

```python
print(10 - 4 - 3)
print(10 - (4 - 3))
```

<details><summary>Answer</summary>

```
3
9
```

</details>

**Predict 4**

```python
print(-3 ** 2)
print((-3) ** 2)
```

<details><summary>Answer</summary>

```
-9
9
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Add brackets so this prints 20.

Starting code:

```python
print(2 + 3 * 4)
```

<details><summary>One possible answer</summary>

```python
print((2 + 3) * 4)
```

Output:

```
20
```

</details>

### 2. 🟢 Easy

Print the average of 80, 90 and 70. It should be 80.0.

Starting code:

```python
print(80 + 90 + 70 / 3)
```

<details><summary>One possible answer</summary>

```python
print((80 + 90 + 70) / 3)
```

Output:

```
80.0
```

</details>

### 3. 🟢 Easy

Square -5 so the answer is 25.

<details><summary>One possible answer</summary>

```python
print((-5) ** 2)
```

Output:

```
25
```

</details>

### 4. 🟡 Medium

3 pizzas at 250 and 2 drinks at 40, plus 50 delivery. Print the total in one line, with no brackets.

<details><summary>One possible answer</summary>

```python
print(3 * 250 + 2 * 40 + 50)
```

Output:

```
880
```

</details>

### 5. 🟡 Medium

Add brackets so this prints 2.0.

Starting code:

```python
print(6 + 2 / 2 + 2)
```

<details><summary>One possible answer</summary>

```python
print((6 + 2) / (2 + 2))
```

Output:

```
2.0
```

</details>

### 6. 🟡 Medium

Convert 98.6 °F to °C: `(fahrenheit - 32) * 5 / 9`. Store it in `celsius` and print it.

<details><summary>One possible answer</summary>

```python
fahrenheit = 98.6
celsius = (fahrenheit - 32) * 5 / 9
print(celsius)
```

Output:

```
37.0
```

</details>

### 7. 🔴 Challenge

Predict, then check: `print(2 ** 3 ** 2)`. Powers are worked out right to left. Then add brackets so it prints 64.

<details><summary>One possible answer</summary>

```python
print(2 ** 3 ** 2)
print((2 ** 3) ** 2)
```

Output:

```
512
64
```

</details>

### 8. 🔴 Challenge

Find the average of 4 marks: 72, 85, 90 and 61. Store the marks in 4 variables and print the average.

<details><summary>One possible answer</summary>

```python
m1 = 72
m2 = 85
m3 = 90
m4 = 61
print((m1 + m2 + m3 + m4) / 4)
```

Output:

```
77.0
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
