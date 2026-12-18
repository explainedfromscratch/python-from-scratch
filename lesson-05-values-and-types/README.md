# Lesson 5: Values and Types: int, float, str, bool

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-05-values-and-types/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
5.0
14
77
<class 'NoneType'>
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(type(True))
print(type("True"))
```

<details><summary>Answer</summary>

```
<class 'bool'>
<class 'str'>
```

</details>

**Predict 2**

```python
print(10 / 2)
print(type(10 / 2))
```

<details><summary>Answer</summary>

```
5.0
<class 'float'>
```

</details>

**Predict 3**

```python
print("3" + "4")
print(3 + 4)
```

<details><summary>Answer</summary>

```
34
7
```

</details>

**Predict 4**

```python
print(type(-5))
print(type("-5"))
print(type(0.0))
```

<details><summary>Answer</summary>

```
<class 'int'>
<class 'str'>
<class 'float'>
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print the type of 42.

<details><summary>One possible answer</summary>

```python
print(type(42))
```

Output:

```
<class 'int'>
```

</details>

### 2. 🟢 Easy

Print the type of 9.99, and the type of "9.99".

<details><summary>One possible answer</summary>

```python
print(type(9.99))
print(type("9.99"))
```

Output:

```
<class 'float'>
<class 'str'>
```

</details>

### 3. 🟢 Easy

This gives a NameError. Fix it.

Starting code:

```python
print(false)
```

<details><summary>One possible answer</summary>

```python
print(False)
```

Output:

```
False
```

</details>

### 4. 🟡 Medium

This gives a TypeError. Fix it so it prints `Age: 20`.

Starting code:

```python
print("Age: " + 20)
```

<details><summary>One possible answer</summary>

```python
print("Age:", 20)
```

Output:

```
Age: 20
```

</details>

### 5. 🟡 Medium

Divide 9 by 3 with `/`. Print the result, then its type.

<details><summary>One possible answer</summary>

```python
print(9 / 3)
print(type(9 / 3))
```

Output:

```
3.0
<class 'float'>
```

</details>

### 6. 🟡 Medium

Print the type of one value of each of the four types.

<details><summary>One possible answer</summary>

```python
print(type(1))
print(type(1.5))
print(type("one"))
print(type(True))
```

Output:

```
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

</details>

### 7. 🔴 Challenge

Sort these into int, float, str and bool, then check each with `type()`: `0`, `"0"`, `0.0`, `False`, `"False"`, `-12`, `1.0`

<details><summary>One possible answer</summary>

```python
print(type(0))
print(type("0"))
print(type(0.0))
print(type(False))
print(type("False"))
print(type(-12))
print(type(1.0))
```

Output:

```
<class 'int'>
<class 'str'>
<class 'float'>
<class 'bool'>
<class 'str'>
<class 'int'>
<class 'float'>
```

</details>

### 8. 🔴 Challenge

With ONE print, show 7 three times as three different types. Then, with one more print, show all three types.

<details><summary>One possible answer</summary>

```python
print(7, 7.0, "7")
print(type(7), type(7.0), type("7"))
```

Output:

```
7 7.0 7
<class 'int'> <class 'float'> <class 'str'>
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
