# Lesson 4: print() and Comments

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-04-print-and-comments/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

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

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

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

**Predict 2**

```python
print("Hi" + "there")
print("Hi", "there")
```

<details><summary>Answer</summary>

```
Hithere
Hi there
```

</details>

**Predict 3**

```python
print("5" + "5" + "5")
print(5 + 5 + 5)
```

<details><summary>Answer</summary>

```
555
15
```

</details>

**Predict 4**

```python
print("1", "2", "3", sep="")
print("A", end="-")
print("B")
```

<details><summary>Answer</summary>

```
123
A-B
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

This gives a NameError. Fix it.

Starting code:

```python
print(Hello)
```

<details><summary>One possible answer</summary>

```python
print("Hello")
```

Output:

```
Hello
```

</details>

### 2. 🟢 Easy

Join "Hello, ", "Asha" and "!" with `+` so it prints `Hello, Asha!`.

<details><summary>One possible answer</summary>

```python
print("Hello, " + "Asha" + "!")
```

Output:

```
Hello, Asha!
```

</details>

### 3. 🟢 Easy

Print today's date as `2026/12/20` using three values and `sep=`.

<details><summary>One possible answer</summary>

```python
print("2026", "12", "20", sep="/")
```

Output:

```
2026/12/20
```

</details>

### 4. 🟡 Medium

Print a 3-line shop receipt: item and price on each line, then a total. Add a comment above each part.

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

### 5. 🟡 Medium

Use ONE print and `\n` to print a 3-line address.

<details><summary>One possible answer</summary>

```python
print("12 MG Road\nPune\nIndia")
```

Output:

```
12 MG Road
Pune
India
```

</details>

### 6. 🟡 Medium

Use two prints and `end=` so the output is one line: `Loading... 100%`

<details><summary>One possible answer</summary>

```python
print("Loading...", end=" ")
print("100%")
```

Output:

```
Loading... 100%
```

</details>

### 7. 🔴 Challenge

Print this small table using `sep=`:

```
Item | Qty | Price
Tea | 2 | 40
Cake | 1 | 60
```

<details><summary>One possible answer</summary>

```python
print("Item", "Qty", "Price", sep=" | ")
print("Tea", 2, 40, sep=" | ")
print("Cake", 1, 60, sep=" | ")
```

Output:

```
Item | Qty | Price
Tea | 2 | 40
Cake | 1 | 60
```

</details>

### 8. 🔴 Challenge

Without deleting anything, use comments so this program prints only `one` and `four`.

Starting code:

```python
print("one")
print("two")
print("three")
print("four")
```

<details><summary>One possible answer</summary>

```python
print("one")
# print("two")
# print("three")
print("four")
```

Output:

```
one
four
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
