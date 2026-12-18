# Lesson 9: Dynamic Typing and type()

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-09-dynamic-typing/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
5 <class 'int'>
five <class 'str'>
5.0 <class 'float'>
7
7.0
5.0 <class 'float'>
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
x = 10
x = x / 2
print(x, type(x))
```

<details><summary>Answer</summary>

```
5.0 <class 'float'>
```

</details>

**Predict 2**

```python
x = 5
x = "hi"
print(type(x))
```

<details><summary>Answer</summary>

```
<class 'str'>
```

</details>

**Predict 3**

```python
print(type(2 + 3.0))
print(type(2 + 3))
```

<details><summary>Answer</summary>

```
<class 'float'>
<class 'int'>
```

</details>

**Predict 4**

```python
a = 7
b = a / 7
print(b, type(b))
```

<details><summary>Answer</summary>

```
1.0 <class 'float'>
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Make ONE variable point at an int, then a float, then a str. Print its type() after each.

<details><summary>One possible answer</summary>

```python
v = 3
print(type(v))
v = 3.5
print(type(v))
v = "three"
print(type(v))
```

Output:

```
<class 'int'>
<class 'float'>
<class 'str'>
```

</details>

### 2. 🟢 Easy

Print the type of `4 * 2.5`.

<details><summary>One possible answer</summary>

```python
print(type(4 * 2.5))
```

Output:

```
<class 'float'>
```

</details>

### 3. 🟢 Easy

This gives a TypeError. Fix the first line so it prints 21.

Starting code:

```python
age = "20"
print(age + 1)
```

<details><summary>One possible answer</summary>

```python
age = 20
print(age + 1)
```

Output:

```
21
```

</details>

### 4. 🟡 Medium

Which of these are floats? Decide, then run it to check.

Starting code:

```python
print(type(6 / 2))
print(type(6 * 2))
print(type(6 + 2.0))
```

<details><summary>One possible answer</summary>

```python
print(type(6 / 2))
print(type(6 * 2))
print(type(6 + 2.0))
```

Output:

```
<class 'float'>
<class 'int'>
<class 'float'>
```

</details>

### 5. 🟡 Medium

Start with `price = 100`. Halve it with `price = price / 2`, then print the price and its type.

<details><summary>One possible answer</summary>

```python
price = 100
price = price / 2
print(price, type(price))
```

Output:

```
50.0 <class 'float'>
```

</details>

### 6. 🟡 Medium

This gives a TypeError. Fix the print line using commas, so it prints `Asha is 20`.

Starting code:

```python
name = "Asha"
age = 20
print(name + " is " + age)
```

<details><summary>One possible answer</summary>

```python
name = "Asha"
age = 20
print(name, "is", age)
```

Output:

```
Asha is 20
```

</details>

### 7. 🔴 Challenge

Track the type: start `value = 1`, then `value = value * 2.0`, then `value = "done"`. Print the value and its type after each step.

<details><summary>One possible answer</summary>

```python
value = 1
print(value, type(value))
value = value * 2.0
print(value, type(value))
value = "done"
print(value, type(value))
```

Output:

```
1 <class 'int'>
2.0 <class 'float'>
done <class 'str'>
```

</details>

### 8. 🔴 Challenge

Use two variables so the program prints `<class 'bool'>` and then `<class 'NoneType'>`.

<details><summary>One possible answer</summary>

```python
flag = True
print(type(flag))
nothing = None
print(type(nothing))
```

Output:

```
<class 'bool'>
<class 'NoneType'>
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
