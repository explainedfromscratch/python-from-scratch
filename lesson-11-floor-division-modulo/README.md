# Lesson 11: Floor Division and Modulo (// and %)

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-11-floor-division-modulo/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
3.4
3
2
0
1
2 hours
15 minutes
-4
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(17 // 5, 17 % 5)
```

<details><summary>Answer</summary>

```
3 2
```

</details>

**Predict 2**

```python
print(-7 // 2)
```

<details><summary>Answer</summary>

```
-4
```

</details>

**Predict 3**

```python
print(20 % 4)
print(21 % 4)
```

<details><summary>Answer</summary>

```
0
1
```

</details>

**Predict 4**

```python
print(9 // 10)
print(9 % 10)
```

<details><summary>Answer</summary>

```
0
9
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Turn 200 minutes into hours and minutes. Print both.

<details><summary>One possible answer</summary>

```python
minutes = 200
print(minutes // 60)
print(minutes % 60)
```

Output:

```
3
20
```

</details>

### 2. 🟢 Easy

Use `%` to print the remainder when 50 is divided by 7.

<details><summary>One possible answer</summary>

```python
print(50 % 7)
```

Output:

```
1
```

</details>

### 3. 🟢 Easy

Use `% 2` to check 15 and 16. Print both remainders (0 means even, 1 means odd).

<details><summary>One possible answer</summary>

```python
print(15 % 2)
print(16 % 2)
```

Output:

```
1
0
```

</details>

### 4. 🟡 Medium

29 students sit in benches of 3. Print how many benches are full, and how many students are left over.

<details><summary>One possible answer</summary>

```python
students = 29
print(students // 3)
print(students % 3)
```

Output:

```
9
2
```

</details>

### 5. 🟡 Medium

Print the last digit of 4827, using `% 10`.

<details><summary>One possible answer</summary>

```python
print(4827 % 10)
```

Output:

```
7
```

</details>

### 6. 🟡 Medium

This crashes. Change only the number after `%` so it prints 1.

Starting code:

```python
print(10 % 0)
```

<details><summary>One possible answer</summary>

```python
print(10 % 3)
```

Output:

```
1
```

</details>

### 7. 🔴 Challenge

Turn 3725 seconds into hours, minutes and seconds. Print all three.

<details><summary>One possible answer</summary>

```python
seconds = 3725
print(seconds // 3600)
print(seconds % 3600 // 60)
print(seconds % 60)
```

Output:

```
1
2
5
```

</details>

### 8. 🔴 Challenge

Print 7 // 2 and -7 // 2. Then, in a comment, explain why the second one is -4 and not -3.

<details><summary>One possible answer</summary>

```python
print(7 // 2)
print(-7 // 2)
# -7 / 2 is -3.5 and // always rounds down, so it gives -4
```

Output:

```
3
-4
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
