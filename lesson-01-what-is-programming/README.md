# Lesson 1: What Is Programming?

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-01-what-is-programming/lesson.ipynb)

**2 predict questions + 7 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
1267650600228229401496703205376
Boil water
Add tea
Wait 3 minutes
Pour into a cup
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print("Step 1")
print("Step 3")
print("Step 2")
```

<details><summary>Answer</summary>

```
Step 1
Step 3
Step 2
```

</details>

**Predict 2**

```python
print(10 + 5)
print("Done")
```

<details><summary>Answer</summary>

```
15
Done
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print your name.

<details><summary>One possible answer</summary>

```python
print("Asha")
```

Output:

```
Asha
```

</details>

### 2. 🟢 Easy

Print the 3 steps of your morning routine, one step per line, in order.

<details><summary>One possible answer</summary>

```python
print("Wake up")
print("Brush teeth")
print("Drink water")
```

Output:

```
Wake up
Brush teeth
Drink water
```

</details>

### 3. 🟢 Easy

This line has a mistake. Fix it so it prints Hello.

Starting code:

```python
Print("Hello")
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

### 4. 🟡 Medium

Both lines have the same kind of mistake. Fix them.

Starting code:

```python
Print("Tea")
PRINT("Coffee")
```

<details><summary>One possible answer</summary>

```python
print("Tea")
print("Coffee")
```

Output:

```
Tea
Coffee
```

</details>

### 5. 🟡 Medium

Write a 5-step recipe for making a sandwich. One print per step.

<details><summary>One possible answer</summary>

```python
print("Take two slices of bread")
print("Spread butter")
print("Add vegetables")
print("Close the sandwich")
print("Cut it in half")
```

Output:

```
Take two slices of bread
Spread butter
Add vegetables
Close the sandwich
Cut it in half
```

</details>

### 6. 🔴 Challenge

Draw this box using three print lines:

```
+-------+
| Hi!   |
+-------+
```

<details><summary>One possible answer</summary>

```python
print("+-------+")
print("| Hi!   |")
print("+-------+")
```

Output:

```
+-------+
| Hi!   |
+-------+
```

</details>

### 7. 🔴 Challenge

Let Python work out how many seconds are in one day (24 hours × 60 minutes × 60 seconds) and print it.

<details><summary>One possible answer</summary>

```python
print(24 * 60 * 60)
```

Output:

```
86400
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
