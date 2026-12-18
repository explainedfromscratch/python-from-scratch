# Lesson 13: Augmented Assignment (+=, -=, *=)

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-13-augmented-assignment/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
15
1.0
3
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
x = 3
x *= 2
x += 1
print(x)
```

<details><summary>Answer</summary>

```
7
```

</details>

**Predict 2**

```python
score = 10
score -= 4
score *= 3
print(score)
```

<details><summary>Answer</summary>

```
18
```

</details>

**Predict 3**

```python
x = 20
x /= 4
print(x)
```

<details><summary>Answer</summary>

```
5.0
```

</details>

**Predict 4**

```python
n = 17
n //= 5
print(n)
```

<details><summary>Answer</summary>

```
3
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

A wallet starts with 100. Spend 30, then earn 45. Use `-=` and `+=`, then print the wallet.

<details><summary>One possible answer</summary>

```python
wallet = 100
wallet -= 30
wallet += 45
print(wallet)
```

Output:

```
115
```

</details>

### 2. 🟢 Easy

Rewrite the second line using `+=`.

Starting code:

```python
points = 50
points = points + 10
print(points)
```

<details><summary>One possible answer</summary>

```python
points = 50
points += 10
print(points)
```

Output:

```
60
```

</details>

### 3. 🟢 Easy

This is a SyntaxError in Python. Fix it so it prints 2.

Starting code:

```python
lives = 3
lives--
print(lives)
```

<details><summary>One possible answer</summary>

```python
lives = 3
lives -= 1
print(lives)
```

Output:

```
2
```

</details>

### 4. 🟡 Medium

Make a counter `steps` that starts at 0. Add 1 to it three times with `+=`, then print it.

<details><summary>One possible answer</summary>

```python
steps = 0
steps += 1
steps += 1
steps += 1
print(steps)
```

Output:

```
3
```

</details>

### 5. 🟡 Medium

Start `money = 1`. Double it 5 times with `*=`, then print it.

<details><summary>One possible answer</summary>

```python
money = 1
money *= 2
money *= 2
money *= 2
money *= 2
money *= 2
print(money)
```

Output:

```
32
```

</details>

### 6. 🟡 Medium

Start `n = 100`. Halve it 3 times with `//=`, printing after each step.

<details><summary>One possible answer</summary>

```python
n = 100
n //= 2
print(n)
n //= 2
print(n)
n //= 2
print(n)
```

Output:

```
50
25
12
```

</details>

### 7. 🔴 Challenge

A cart starts at 0. Add items costing 250, 99 and 40 with `+=`, then take off a 50 discount with `-=`. Print the total.

<details><summary>One possible answer</summary>

```python
total = 0
total += 250
total += 99
total += 40
total -= 50
print(total)
```

Output:

```
339
```

</details>

### 8. 🔴 Challenge

Predict the final value, then run it to check.

Starting code:

```python
temp = 20
temp += 5
temp *= 2
temp -= 8
temp /= 2
print(temp)
```

<details><summary>One possible answer</summary>

```python
temp = 20
temp += 5
temp *= 2
temp -= 8
temp /= 2
print(temp)
```

Output:

```
21.0
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
