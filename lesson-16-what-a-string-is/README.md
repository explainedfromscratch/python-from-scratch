# Lesson 16: What a String Really Is

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-16-what-a-string-is/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
11
0
hi hi
It's
She said "hi"
Hi
there
Line one
Line two
Python
hahaha!
True
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(len("hello world"))
```

<details><summary>Answer</summary>

```
11
```

</details>

**Predict 2**

```python
print("ha" * 3 + "!")
```

<details><summary>Answer</summary>

```
hahaha!
```

</details>

**Predict 3**

```python
print(len(" "), len(""))
```

<details><summary>Answer</summary>

```
1 0
```

</details>

**Predict 4**

```python
print("cat" in "concatenate")
print("Cat" in "concatenate")
```

<details><summary>Answer</summary>

```
True
False
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print the length of your own name (any name in quotes).

<details><summary>One possible answer</summary>

```python
print(len("Asha"))
```

Output:

```
4
```

</details>

### 2. 🟢 Easy

This is a SyntaxError. Fix the quotes so it prints `It's sunny`.

Starting code:

```python
print('It's sunny')
```

<details><summary>One possible answer</summary>

```python
print("It's sunny")
```

Output:

```
It's sunny
```

</details>

### 3. 🟢 Easy

Use `*` to print a line of 20 dashes.

<details><summary>One possible answer</summary>

```python
print("-" * 20)
```

Output:

```
--------------------
```

</details>

### 4. 🟡 Medium

Print `Good` and `morning` on two lines with ONE print and `\n`.

<details><summary>One possible answer</summary>

```python
print("Good\nmorning")
```

Output:

```
Good
morning
```

</details>

### 5. 🟡 Medium

Join `first = "Asha"` and `last = "Rao"` with a space between them, and print it.

<details><summary>One possible answer</summary>

```python
first = "Asha"
last = "Rao"
print(first + " " + last)
```

Output:

```
Asha Rao
```

</details>

### 6. 🟡 Medium

Check if `"@"` is in `"asha.mail.com"` and print the answer.

<details><summary>One possible answer</summary>

```python
print("@" in "asha.mail.com")
```

Output:

```
False
```

</details>

### 7. 🔴 Challenge

Print a box like this using only `*`, `+` and `\n`:
```
+----+
|    |
+----+
```

<details><summary>One possible answer</summary>

```python
print("+" + "-" * 4 + "+\n|" + " " * 4 + "|\n+" + "-" * 4 + "+")
```

Output:

```
+----+
|    |
+----+
```

</details>

### 8. 🔴 Challenge

Predict the length, then check: `"Hi\nthere"`. Does `\n` count as one character or two?

<details><summary>One possible answer</summary>

```python
print(len("Hi\nthere"))
```

Output:

```
8
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
