# Lesson 7: Why x = x + 1 Works

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-07-reassignment/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
6
30
7
7
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
n = 2
n = n * 3
n = n + 4
print(n)
```

<details><summary>Answer</summary>

```
10
```

</details>

**Predict 2**

```python
x = 2
x = x * x
x = x + 1
print(x)
```

<details><summary>Answer</summary>

```
5
```

</details>

**Predict 3**

```python
a = 1
b = a
a = a + 1
print(a, b)
```

<details><summary>Answer</summary>

```
2 1
```

</details>

**Predict 4**

```python
x = 5
x + 1
print(x)
```

<details><summary>Answer</summary>

```
5
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Make a counter go from 0 to 3: start at 0, add 1 three times, then print it.

<details><summary>One possible answer</summary>

```python
count = 0
count = count + 1
count = count + 1
count = count + 1
print(count)
```

Output:

```
3
```

</details>

### 2. 🟢 Easy

This should print 6 but prints 5. Fix line 2.

Starting code:

```python
x = 5
x + 1
print(x)
```

<details><summary>One possible answer</summary>

```python
x = 5
x = x + 1
print(x)
```

Output:

```
6
```

</details>

### 3. 🟢 Easy

You have 100 rupees and spend 30. Start with `money = 100`, take away 30 with `money = money - 30`, and print it.

<details><summary>One possible answer</summary>

```python
money = 100
money = money - 30
print(money)
```

Output:

```
70
```

</details>

### 4. 🟡 Medium

Rewrite both middle lines with the `+=` shortcut. The output must stay the same.

Starting code:

```python
score = 0
score = score + 5
score = score + 5
print(score)
```

<details><summary>One possible answer</summary>

```python
score = 0
score += 5
score += 5
print(score)
```

Output:

```
10
```

</details>

### 5. 🟡 Medium

Start with `n = 1` and double it four times with `n = n * 2`. Print the result.

<details><summary>One possible answer</summary>

```python
n = 1
n = n * 2
n = n * 2
n = n * 2
n = n * 2
print(n)
```

Output:

```
16
```

</details>

### 6. 🟡 Medium

This gives a NameError. Add one line so it prints 1.

Starting code:

```python
count = count + 1
print(count)
```

<details><summary>One possible answer</summary>

```python
count = 0
count = count + 1
print(count)
```

Output:

```
1
```

</details>

### 7. 🔴 Challenge

A game: you start with `lives = 3`. You lose a life, gain two, then lose one. Print `lives` after each step.

<details><summary>One possible answer</summary>

```python
lives = 3
lives = lives - 1
print(lives)
lives = lives + 2
print(lives)
lives = lives - 1
print(lives)
```

Output:

```
2
4
3
```

</details>

### 8. 🔴 Challenge

A running total: start `total = 0`, add three prices (120, 45 and 35) one line at a time with `+=`, then print `Total: 200`.

<details><summary>One possible answer</summary>

```python
total = 0
total += 120
total += 45
total += 35
print("Total:", total)
```

Output:

```
Total: 200
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
