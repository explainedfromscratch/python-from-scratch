# Lesson 27: Truthy and Falsy Values

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-27-truthy-falsy/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
False False False False False
True True True True True
True
No name given
None <class 'NoneType'>
True
Paid 0
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print(bool("False"))
```

<details><summary>Answer</summary>

```
True
```

</details>

**Predict 2**

```python
print(bool(" "), bool(0.0))
```

<details><summary>Answer</summary>

```
True False
```

</details>

**Predict 3**

```python
name = ""
if name:
    print("hi")
else:
    print("empty")
```

<details><summary>Answer</summary>

```
empty
```

</details>

**Predict 4**

```python
print(bool("0"), bool(0))
```

<details><summary>Answer</summary>

```
True False
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print `bool()` of `0`, `""` and `"hello"` on one line.

<details><summary>One possible answer</summary>

```python
print(bool(0), bool(""), bool("hello"))
```

Output:

```
False False True
```

</details>

### 2. 🟢 Easy

With `name = ""`, use `if not name:` to print `Name is missing`.

<details><summary>One possible answer</summary>

```python
name = ""
if not name:
    print("Name is missing")
```

Output:

```
Name is missing
```

</details>

### 3. 🟢 Easy

Show the difference between a space and an empty string: print `bool(" ")` and `bool("")`.

<details><summary>One possible answer</summary>

```python
print(bool(" "), bool(""))
```

Output:

```
True False
```

</details>

### 4. 🟡 Medium

Ask for a name and strip the spaces. If it is empty, print `Hi friend!`, otherwise `Hi <name>!`.

<details><summary>One possible answer</summary>

```python
name = input("Name? ").strip()
if name:
    print(f"Hi {name}!")
else:
    print("Hi friend!")
```

_When it asks, type: `   `_

Output:

```
Name?    
Hi friend!
```

</details>

### 5. 🟡 Medium

With `x = None`, print whether x is None.

<details><summary>One possible answer</summary>

```python
x = None
print(x is None)
```

Output:

```
True
```

</details>

### 6. 🟡 Medium

This prints `Nothing entered` for a real amount of 0. Fix it so it prints `Paid 0`.

Starting code:

```python
amount = 0
if amount:
    print(f"Paid {amount}")
else:
    print("Nothing entered")
```

<details><summary>One possible answer</summary>

```python
amount = 0
if amount is not None:
    print(f"Paid {amount}")
else:
    print("Nothing entered")
```

Output:

```
Paid 0
```

</details>

### 7. 🔴 Challenge

Ask for a nickname. If they leave it empty, use `Asha` instead (use a one-line if). Print the result.

<details><summary>One possible answer</summary>

```python
nickname = input("Nickname: ").strip()
display = nickname if nickname else "Asha"
print(display)
```

_When it asks, type: ``_

Output:

```
Nickname: 
Asha
```

</details>

### 8. 🔴 Challenge

Count how many answers are filled in: `a = "yes"`, `b = ""`, `c = "no"` (hint: `True` counts as 1).

<details><summary>One possible answer</summary>

```python
a = "yes"
b = ""
c = "no"
print(bool(a) + bool(b) + bool(c))
```

Output:

```
2
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
