# Lesson 17: String Indexing

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-17-string-indexing/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
P n
y
n
o
n
AR
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
word = "Python"
print(word[0], word[-1])
```

<details><summary>Answer</summary>

```
P n
```

</details>

**Predict 2**

```python
word = "Python"
print(word[len(word) - 1])
```

<details><summary>Answer</summary>

```
n
```

</details>

**Predict 3**

```python
s = "hi there"
print(s[2] + s[3])
```

<details><summary>Answer</summary>

```
 t
```

</details>

**Predict 4**

```python
word = "code"
print(word[-4], word[3])
```

<details><summary>Answer</summary>

```
c e
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print the first and the last letter of your name, using `[0]` and `[-1]`.

<details><summary>One possible answer</summary>

```python
name = "Asha"
print(name[0], name[-1])
```

Output:

```
A a
```

</details>

### 2. 🟢 Easy

Print the third letter of `"banana"`. (Careful: which index is the third letter?)

<details><summary>One possible answer</summary>

```python
print("banana"[2])
```

Output:

```
n
```

</details>

### 3. 🟢 Easy

This crashes with an IndexError. Fix it so it prints the last letter, `t`.

Starting code:

```python
word = "cat"
print(word[3])
```

<details><summary>One possible answer</summary>

```python
word = "cat"
print(word[-1])
```

Output:

```
t
```

</details>

### 4. 🟡 Medium

Print the initials of `first = "Ravi"` and `last = "Kumar"` as one string: `RK`.

<details><summary>One possible answer</summary>

```python
first = "Ravi"
last = "Kumar"
print(first[0] + last[0])
```

Output:

```
RK
```

</details>

### 5. 🟡 Medium

Print the second-to-last letter of `"Python"` two ways: with a negative index and with `len()`.

<details><summary>One possible answer</summary>

```python
word = "Python"
print(word[-2])
print(word[len(word) - 2])
```

Output:

```
o
o
```

</details>

### 6. 🟡 Medium

A PIN code is `pin = "560034"`. Print its first digit and its last digit on one line.

<details><summary>One possible answer</summary>

```python
pin = "560034"
print(pin[0], pin[-1])
```

Output:

```
5 4
```

</details>

### 7. 🔴 Challenge

Without running it, write down what `"hello world"[5]` is. Then print it inside brackets, like `[ ]`, to check.

<details><summary>One possible answer</summary>

```python
print("[" + "hello world"[5] + "]")
```

Output:

```
[ ]
```

</details>

### 8. 🔴 Challenge

Print the middle letter of `word = "level"` using `len(word) // 2` as the index.

<details><summary>One possible answer</summary>

```python
word = "level"
print(word[len(word) // 2])
```

Output:

```
v
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
