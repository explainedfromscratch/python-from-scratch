# Lesson 19: Strings Can't Be Changed

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-19-strings-cant-change/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
python
PYTHON
cat cats
bats
Asha
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
name = "python"
name.upper()
print(name)
```

<details><summary>Answer</summary>

```
python
```

</details>

**Predict 2**

```python
s = "cat"
t = s
s = s + "s"
print(t)
```

<details><summary>Answer</summary>

```
cat
```

</details>

**Predict 3**

```python
word = "hello"
word.replace("h", "j")
print(word)
```

<details><summary>Answer</summary>

```
hello
```

</details>

**Predict 4**

```python
a = "hi"
b = a.upper()
print(a, b)
```

<details><summary>Answer</summary>

```
hi HI
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

This prints `python`. Fix it so it prints `PYTHON`.

Starting code:

```python
name = "python"
name.upper()
print(name)
```

<details><summary>One possible answer</summary>

```python
name = "python"
name = name.upper()
print(name)
```

Output:

```
PYTHON
```

</details>

### 2. 🟢 Easy

Keep both: put `"hello".upper()` in a new name `loud`, then print the original and `loud`.

<details><summary>One possible answer</summary>

```python
word = "hello"
loud = word.upper()
print(word, loud)
```

Output:

```
hello HELLO
```

</details>

### 3. 🟢 Easy

This crashes with a TypeError. Fix it so it prints `bat` (build a new string).

Starting code:

```python
s = "cat"
s[0] = "b"
print(s)
```

<details><summary>One possible answer</summary>

```python
s = "cat"
s = "b" + s[1:]
print(s)
```

Output:

```
bat
```

</details>

### 4. 🟡 Medium

Capitalise the name the right way: turn `name = "ravi"` into `Ravi` using `[0]`, `.upper()` and a slice.

<details><summary>One possible answer</summary>

```python
name = "ravi"
name = name[0].upper() + name[1:]
print(name)
```

Output:

```
Ravi
```

</details>

### 5. 🟡 Medium

Change the last letter of `word = "cart"` to make `care`.

<details><summary>One possible answer</summary>

```python
word = "cart"
word = word[:-1] + "e"
print(word)
```

Output:

```
care
```

</details>

### 6. 🟡 Medium

Predict, then run: `a = "x"`, `b = a`, `a = a * 3`. What are `a` and `b` now? Print both.

<details><summary>One possible answer</summary>

```python
a = "x"
b = a
a = a * 3
print(a, b)
```

Output:

```
xxx x
```

</details>

### 7. 🔴 Challenge

Turn `"hello world"` into `"Hello world"` (only the very first letter capital) without any method except `upper()`.

<details><summary>One possible answer</summary>

```python
s = "hello world"
s = s[0].upper() + s[1:]
print(s)
```

Output:

```
Hello world
```

</details>

### 8. 🔴 Challenge

Swap the first and last letters of `word = "python"` to get `nythop`.

<details><summary>One possible answer</summary>

```python
word = "python"
word = word[-1] + word[1:-1] + word[0]
print(word)
```

Output:

```
nythop
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
