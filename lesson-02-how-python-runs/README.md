# Lesson 2: How Python Runs Your Code

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-02-how-python-runs/lesson.ipynb)

**3 predict questions + 6 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
Good morning
Let's learn Python
One line at a time
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print("one")
print("two")
prnt("three")
print("four")
```

<details><summary>Answer</summary>

```
one
two
Traceback (most recent call last):
  File "main.py", line 3, in <module>
    prnt("three")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

</details>

**Predict 2**

```python
print("A")
print(10 / 0)
print("C")
```

<details><summary>Answer</summary>

```
A
Traceback (most recent call last):
  File "main.py", line 2, in <module>
    print(10 / 0)
          ~~~^~~
ZeroDivisionError: division by zero
```

</details>

**Predict 3**

```python
print("first")
print("second"
```

<details><summary>Answer</summary>

```
  File "main.py", line 2
    print("second"
         ^
SyntaxError: '(' was never closed
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Change the order so "One line at a time" prints second.

Starting code:

```python
print("Good morning")
print("Let's learn Python")
print("One line at a time")
```

<details><summary>One possible answer</summary>

```python
print("Good morning")
print("One line at a time")
print("Let's learn Python")
```

Output:

```
Good morning
One line at a time
Let's learn Python
```

</details>

### 2. 🟢 Easy

This code has a missing bracket, so nothing prints. Fix it.

Starting code:

```python
print("Hello")
print("World"
```

<details><summary>One possible answer</summary>

```python
print("Hello")
print("World")
```

Output:

```
Hello
World
```

</details>

### 3. 🟡 Medium

This countdown is in the wrong order. Reorder the lines so it prints 3, 2, 1, Go!

Starting code:

```python
print("1")
print("Go!")
print("3")
print("2")
```

<details><summary>One possible answer</summary>

```python
print("3")
print("2")
print("1")
print("Go!")
```

Output:

```
3
2
1
Go!
```

</details>

### 4. 🟡 Medium

This program stops before the end. Find the mistake and fix it, so all three lines print.

Starting code:

```python
print("Start")
print("Middle)
print("End")
```

<details><summary>One possible answer</summary>

```python
print("Start")
print("Middle")
print("End")
```

Output:

```
Start
Middle
End
```

</details>

### 5. 🟡 Medium

Line 2 crashes, so line 3 never runs. Change line 2 to multiply instead of divide by zero, so all 3 lines print.

Starting code:

```python
print("A")
print(10 / 0)
print("C")
```

<details><summary>One possible answer</summary>

```python
print("A")
print(10 * 2)
print("C")
```

Output:

```
A
20
C
```

</details>

### 6. 🔴 Challenge

Write a 5-line mini story, one sentence per line. Then delete one closing bracket on purpose, run it, and read the error: which line does Python point to? Fix it again.

<details><summary>One possible answer</summary>

```python
print("Riya opened her laptop.")
print("She typed her first line of Python.")
print("It printed Hello!")
print("She smiled.")
print("Then she wrote another.")
```

Output:

```
Riya opened her laptop.
She typed her first line of Python.
It printed Hello!
She smiled.
Then she wrote another.
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
