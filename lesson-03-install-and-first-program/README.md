# Lesson 3: Install Python and Run Your First Program

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-03-install-and-first-program/lesson.ipynb)

**3 predict questions + 6 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
Hello, world!
5
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
10 * 2
print("done")
```

<details><summary>Answer</summary>

```
done
```

</details>

**Predict 2**

```python
5 + 5
print(5 + 5)
100
```

<details><summary>Answer</summary>

```
10
```

</details>

**Predict 3**

```python
print(7 * 6)
7 * 6
```

<details><summary>Answer</summary>

```
42
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Create `hello.py` that prints your name and your city on two lines. Run it from the terminal.

<details><summary>One possible answer</summary>

```python
print("Asha")
print("Pune")
```

Output:

```
Asha
Pune
```

</details>

### 2. 🟢 Easy

This file shows nothing when you run it. Make it show the answer.

Starting code:

```python
365 * 24
```

<details><summary>One possible answer</summary>

```python
print(365 * 24)
```

Output:

```
8760
```

</details>

### 3. 🟢 Easy

At the Python prompt (`>>>`), work out 19.99 * 3. Then do the same in a file, so the answer is shown.

<details><summary>One possible answer</summary>

```python
print(19.99 * 3)
```

Output:

```
59.97
```

</details>

### 4. 🟡 Medium

Create `about_me.py` that prints 3 lines: your name, your favourite food, and the number of days in 3 weeks (let Python calculate it).

<details><summary>One possible answer</summary>

```python
print("Asha")
print("Dosa")
print(3 * 7)
```

Output:

```
Asha
Dosa
21
```

</details>

### 5. 🟡 Medium

Shopping maths. Print, on separate lines: the cost of 4 notebooks at 45 each, the cost of 2 pens at 10 each, and the total.

<details><summary>One possible answer</summary>

```python
print(4 * 45)
print(2 * 10)
print(4 * 45 + 2 * 10)
```

Output:

```
180
20
200
```

</details>

### 6. 🔴 Challenge

Print the 7 times table from 7 × 1 to 7 × 5, letting Python do each multiplication.

<details><summary>One possible answer</summary>

```python
print(7 * 1)
print(7 * 2)
print(7 * 3)
print(7 * 4)
print(7 * 5)
```

Output:

```
7
14
21
28
35
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
