# Lesson 30: for Loops

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-30-for-loops/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
c
a
t
done
3
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
for letter in "cat":
    print(letter)
```

<details><summary>Answer</summary>

```
c
a
t
```

</details>

**Predict 2**

```python
total = 0
for ch in "abc":
    total = total + 1
print(total)
```

<details><summary>Answer</summary>

```
3
```

</details>

**Predict 3**

```python
for ch in "hi":
    print(ch * 2)
```

<details><summary>Answer</summary>

```
hh
ii
```

</details>

**Predict 4**

```python
word = "abc"
for ch in word:
    print(ch)
print("done")
```

<details><summary>Answer</summary>

```
a
b
c
done
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print each letter of `"python"` on its own line.

<details><summary>One possible answer</summary>

```python
for letter in "python":
    print(letter)
```

Output:

```
p
y
t
h
o
n
```

</details>

### 2. 🟢 Easy

This stops with an IndentationError. Fix it.

Starting code:

```python
for letter in "cat":
print(letter)
```

<details><summary>One possible answer</summary>

```python
for letter in "cat":
    print(letter)
```

Output:

```
c
a
t
```

</details>

### 3. 🟢 Easy

Count the letters in `"banana"` with a for loop (no `len()`).

<details><summary>One possible answer</summary>

```python
count = 0
for ch in "banana":
    count += 1
print(count)
```

Output:

```
6
```

</details>

### 4. 🟡 Medium

Count the vowels in `word = "education"` (hint: `ch in "aeiou"`).

<details><summary>One possible answer</summary>

```python
word = "education"
vowels = 0
for ch in word:
    if ch in "aeiou":
        vowels += 1
print(vowels)
```

Output:

```
5
```

</details>

### 5. 🟡 Medium

Print each letter of `"cat"` in capitals.

<details><summary>One possible answer</summary>

```python
for ch in "cat":
    print(ch.upper())
```

Output:

```
C
A
T
```

</details>

### 6. 🟡 Medium

Ask for a word and build a new string where every letter is doubled (`cat` becomes `ccaatt`).

<details><summary>One possible answer</summary>

```python
word = input("Word: ")
result = ""
for ch in word:
    result = result + ch * 2
print(result)
```

_When it asks, type: `cat`_

Output:

```
Word: cat
ccaatt
```

</details>

### 7. 🔴 Challenge

Reverse `"hello"` with a for loop (no slicing).

<details><summary>One possible answer</summary>

```python
rev = ""
for ch in "hello":
    rev = ch + rev
print(rev)
```

Output:

```
olleh
```

</details>

### 8. 🔴 Challenge

Count how many times `a` appears in `"banana"` without `.count()`.

<details><summary>One possible answer</summary>

```python
count = 0
for ch in "banana":
    if ch == "a":
        count += 1
print(count)
```

Output:

```
3
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
