# Lesson 15: Converting Types (int, float, str)

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-15-converting-types/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
105 15
43
3
4
3.5
7.0
I am 20
False True False True
3
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(int(3.99))
```

<details><summary>Answer</summary>

```
3
```

</details>

**Predict 2**

```python
print("10" + "5", int("10") + int("5"))
```

<details><summary>Answer</summary>

```
105 15
```

</details>

**Predict 3**

```python
print(float(7), int(7.0))
```

<details><summary>Answer</summary>

```
7.0 7
```

</details>

**Predict 4**

```python
print(int(-3.99))
```

<details><summary>Answer</summary>

```
-3
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Convert the text "25" to a number and print it plus 5.

<details><summary>One possible answer</summary>

```python
print(int("25") + 5)
```

Output:

```
30
```

</details>

### 2. 🟢 Easy

This gives a TypeError. Fix it with str() so it prints `Score: 90`.

Starting code:

```python
score = 90
print("Score: " + score)
```

<details><summary>One possible answer</summary>

```python
score = 90
print("Score: " + str(score))
```

Output:

```
Score: 90
```

</details>

### 3. 🟢 Easy

Print `float("2.5")` multiplied by 4.

<details><summary>One possible answer</summary>

```python
print(float("2.5") * 4)
```

Output:

```
10.0
```

</details>

### 4. 🟡 Medium

This crashes with a ValueError. Fix it so it prints 12.

Starting code:

```python
print(int("12.7"))
```

<details><summary>One possible answer</summary>

```python
print(int(float("12.7")))
```

Output:

```
12
```

</details>

### 5. 🟡 Medium

Print `int(9.99)` and `round(9.99)` on one line. Why are they different?

<details><summary>One possible answer</summary>

```python
print(int(9.99), round(9.99))
```

Output:

```
9 10
```

</details>

### 6. 🟡 Medium

Print the type of `"7"`, then the type of `int("7")`.

<details><summary>One possible answer</summary>

```python
print(type("7"))
print(type(int("7")))
```

Output:

```
<class 'str'>
<class 'int'>
```

</details>

### 7. 🔴 Challenge

A price arrives as text: `price = "249.50"`. Convert it, add 18% tax, and print the total rounded to 2 places.

<details><summary>One possible answer</summary>

```python
price = "249.50"
total = float(price) * 1.18
print(round(total, 2))
```

Output:

```
294.41
```

</details>

### 8. 🔴 Challenge

Two numbers arrive as text: `a = "8"` and `b = "3"`. Print them joined as text (83), then added as numbers (11).

<details><summary>One possible answer</summary>

```python
a = "8"
b = "3"
print(a + b)
print(int(a) + int(b))
```

Output:

```
83
11
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
