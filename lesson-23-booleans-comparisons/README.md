# Lesson 23: Booleans and Comparisons

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-23-booleans-comparisons/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
True
False
<class 'bool'>
True False
True False
True
True
True
False
True
False
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
x = 7
print(1 < x < 10)
```

<details><summary>Answer</summary>

```
True
```

</details>

**Predict 2**

```python
print(3 == 3.0)
```

<details><summary>Answer</summary>

```
True
```

</details>

**Predict 3**

```python
print("Zebra" < "apple")
```

<details><summary>Answer</summary>

```
True
```

</details>

**Predict 4**

```python
print(10 == "10")
```

<details><summary>Answer</summary>

```
False
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Check if a number is between 1 and 100 (both included). Use `n = 57`.

<details><summary>One possible answer</summary>

```python
n = 57
print(1 <= n <= 100)
```

Output:

```
True
```

</details>

### 2. 🟢 Easy

Print whether `age = 16` is old enough to vote (18 or more).

<details><summary>One possible answer</summary>

```python
age = 16
print(age >= 18)
```

Output:

```
False
```

</details>

### 3. 🟢 Easy

This stops with a NameError. Fix it so it prints `5`.

Starting code:

```python
x == 5
print(x)
```

<details><summary>One possible answer</summary>

```python
x = 5
print(x)
```

Output:

```
5
```

</details>

### 4. 🟡 Medium

Check whether `n = 14` is even (hint: the remainder after dividing by 2 is 0).

<details><summary>One possible answer</summary>

```python
n = 14
print(n % 2 == 0)
```

Output:

```
True
```

</details>

### 5. 🟡 Medium

Check whether the word `"Python"` has more than 5 letters.

<details><summary>One possible answer</summary>

```python
word = "Python"
print(len(word) > 5)
```

Output:

```
True
```

</details>

### 6. 🟡 Medium

Compare `"Apple"` and `"apple"` so that capitals do not matter. It should print `True`.

<details><summary>One possible answer</summary>

```python
print("Apple".lower() == "apple".lower())
```

Output:

```
True
```

</details>

### 7. 🔴 Challenge

A word is a palindrome if it reads the same backwards. Check `word = "level"`.

<details><summary>One possible answer</summary>

```python
word = "level"
print(word == word[::-1])
```

Output:

```
True
```

</details>

### 8. 🔴 Challenge

Store two checks for `password = "python123"`: is it at least 8 characters, and is it different from `"password"`? Print both on one line.

<details><summary>One possible answer</summary>

```python
password = "python123"
long_enough = len(password) >= 8
not_obvious = password != "password"
print(long_enough, not_obvious)
```

Output:

```
True True
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
