# Lesson 20: Essential String Methods

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-20-string-methods/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
HELLO WORLD hello world Hello World
[hi]
['a', 'b', 'c']
['I', 'love', 'Python']
a-b-c
I like dogs
True
True
3
-1 2
Asha Sharma
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print("-".join("abc"))
```

<details><summary>Answer</summary>

```
a-b-c
```

</details>

**Predict 2**

```python
print("  hi  ".strip() + "!")
```

<details><summary>Answer</summary>

```
hi!
```

</details>

**Predict 3**

```python
print("banana".replace("a", "o"))
```

<details><summary>Answer</summary>

```
bonono
```

</details>

**Predict 4**

```python
print("cat".find("z"))
```

<details><summary>Answer</summary>

```
-1
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Clean up `"  ASHA sharma "` into `Asha Sharma`.

<details><summary>One possible answer</summary>

```python
name = "  ASHA sharma "
print(name.strip().title())
```

Output:

```
Asha Sharma
```

</details>

### 2. 🟢 Easy

Print `"python"` in capital letters.

<details><summary>One possible answer</summary>

```python
print("python".upper())
```

Output:

```
PYTHON
```

</details>

### 3. 🟢 Easy

Count how many times `"s"` appears in `"mississippi"`.

<details><summary>One possible answer</summary>

```python
print("mississippi".count("s"))
```

Output:

```
4
```

</details>

### 4. 🟡 Medium

Join the letters of `"abc"` with `" + "` between them, to print `a + b + c`.

<details><summary>One possible answer</summary>

```python
print(" + ".join("abc"))
```

Output:

```
a + b + c
```

</details>

### 5. 🟡 Medium

Turn the date `"2026-12-19"` into `2026/12/19` with `replace()`.

<details><summary>One possible answer</summary>

```python
print("2026-12-19".replace("-", "/"))
```

Output:

```
2026/12/19
```

</details>

### 6. 🟡 Medium

This crashes with a ValueError. Use `find()` instead so it prints `-1`.

Starting code:

```python
print("hello".index("z"))
```

<details><summary>One possible answer</summary>

```python
print("hello".find("z"))
```

Output:

```
-1
```

</details>

### 7. 🔴 Challenge

Split `"red,green,blue"` on commas, then join the pieces with `" | "` to print `red | green | blue`.

<details><summary>One possible answer</summary>

```python
colors = "red,green,blue".split(",")
print(" | ".join(colors))
```

Output:

```
red | green | blue
```

</details>

### 8. 🔴 Challenge

Get the user name before the `@` in `email = "asha@mail.com"` using `find()` and a slice.

<details><summary>One possible answer</summary>

```python
email = "asha@mail.com"
print(email[:email.find("@")])
```

Output:

```
asha
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
