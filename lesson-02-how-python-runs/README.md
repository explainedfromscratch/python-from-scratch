# Lesson 2: How Python Runs Your Code

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-02-how-python-runs/lesson.ipynb) · [Full course playlist]([PLAYLIST LINK])

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
Good morning
Let's learn Python
One line at a time
```

## 2. Predict, then check
What does this print? Decide first, then run it.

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

## 3. Your turn

**Task 1.** Change the order of the three lines above so "One line at a time" prints second.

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

**Task 2.** This code has a missing bracket. Fix it:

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

_All outputs checked with Python 3.15.3._
