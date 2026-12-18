# Lesson 10: Arithmetic Operators (+ - * / **)

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-10-arithmetic-operators/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
10
4
21
3.5
2.0
1024
3.0
-3
1
8
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(7 / 7)
print(3 ** 2)
```

<details><summary>Answer</summary>

```
1.0
9
```

</details>

**Predict 2**

```python
print(10 / 4)
print(10 * 4)
```

<details><summary>Answer</summary>

```
2.5
40
```

</details>

**Predict 3**

```python
print(2 ** 5)
print(5 ** 2)
```

<details><summary>Answer</summary>

```
32
25
```

</details>

**Predict 4**

```python
print(2 ^ 3)
print(2 ** 3)
```

<details><summary>Answer</summary>

```
1
8
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

A rectangle is 7 by 3. Print its area, then its perimeter.

<details><summary>One possible answer</summary>

```python
print(7 * 3)
print(2 * (7 + 3))
```

Output:

```
21
20
```

</details>

### 2. 🟢 Easy

This should print 16. Fix it.

Starting code:

```python
print(2 ^ 4)
```

<details><summary>One possible answer</summary>

```python
print(2 ** 4)
```

Output:

```
16
```

</details>

### 3. 🟢 Easy

Print 1000 divided by 8.

<details><summary>One possible answer</summary>

```python
print(1000 / 8)
```

Output:

```
125.0
```

</details>

### 4. 🟡 Medium

Use `**` to print the square of 12, then the cube of 12.

<details><summary>One possible answer</summary>

```python
print(12 ** 2)
print(12 ** 3)
```

Output:

```
144
1728
```

</details>

### 5. 🟡 Medium

Use `** 0.5` to print the square root of 144.

<details><summary>One possible answer</summary>

```python
print(144 ** 0.5)
```

Output:

```
12.0
```

</details>

### 6. 🟡 Medium

Convert 30 °C to °F: `fahrenheit = celsius * 9 / 5 + 32`. Use variables and print the result.

<details><summary>One possible answer</summary>

```python
celsius = 30
fahrenheit = celsius * 9 / 5 + 32
print(fahrenheit)
```

Output:

```
86.0
```

</details>

### 7. 🔴 Challenge

A bill: 4 pens at 15 and 2 notebooks at 45. Store the total in `total`, print it, then print each person's share if 3 friends split it.

<details><summary>One possible answer</summary>

```python
total = 4 * 15 + 2 * 45
print(total)
print(total / 3)
```

Output:

```
150
50.0
```

</details>

### 8. 🔴 Challenge

On a chessboard, square 1 has 1 grain of rice and every square doubles. Square 64 has 2 to the power 63 grains. Print that number.

<details><summary>One possible answer</summary>

```python
print(2 ** 63)
```

Output:

```
9223372036854775808
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
