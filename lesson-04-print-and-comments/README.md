# Lesson 4: print() and Comments

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-04-print-and-comments/lesson.ipynb) · [Full course playlist]([PLAYLIST LINK])

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
10
55
Name: Asha Age: 20
2026-12-19
Loading...done

line 1
line 2
```

## 2. Predict, then check
What does this print? Decide first, then run it.

```python
print("a", "b")
print("c", end="")
print("d")
```

<details><summary>Answer</summary>

```
a b
cd
```

</details>

## 3. Your turn

**Task 1.** Print a 3-line shop receipt: item and price on each line, then a total. Add a comment above each part.

<details><summary>One possible answer</summary>

```python
# items
print("Tea:", 20)
print("Biscuits:", 30)
# total
print("Total:", 20 + 30)
```

Output:

```
Tea: 20
Biscuits: 30
Total: 50
```

</details>

**Task 2.** Print today's date as `2026/12/20` using three values and `sep=`.

<details><summary>One possible answer</summary>

```python
print("2026", "12", "20", sep="/")
```

Output:

```
2026/12/20
```

</details>

**Task 3.** `print(Hello)` gives a NameError. Fix it.

<details><summary>One possible answer</summary>

```python
print("Hello")
```

Output:

```
Hello
```

</details>

_All outputs checked with Python 3.15.3._
