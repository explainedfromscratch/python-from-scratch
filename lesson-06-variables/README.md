# Lesson 6: Variables Are Name Tags, Not Boxes

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-06-variables/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
25
26
10
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
a = 10
b = a
a = 20
print(b)
```

<details><summary>Answer</summary>

```
10
```

</details>

**Predict 2**

```python
x = "cat"
y = x
x = "dog"
print(x, y)
```

<details><summary>Answer</summary>

```
dog cat
```

</details>

**Predict 3**

```python
n = 5
n = 7
print(n)
```

<details><summary>Answer</summary>

```
7
```

</details>

**Predict 4**

```python
a = 1
b = 2
a = b
print(a, b)
```

<details><summary>Answer</summary>

```
2 2
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Create a variable `name` and a variable `city`, then print both.

<details><summary>One possible answer</summary>

```python
name = "Asha"
city = "Pune"
print(name, city)
```

Output:

```
Asha Pune
```

</details>

### 2. 🟢 Easy

This gives a NameError. Fix it (keep the print line).

Starting code:

```python
print(score)
```

<details><summary>One possible answer</summary>

```python
score = 0
print(score)
```

Output:

```
0
```

</details>

### 3. 🟢 Easy

Create `price = 49.99` and print its type.

<details><summary>One possible answer</summary>

```python
price = 49.99
print(type(price))
```

Output:

```
<class 'float'>
```

</details>

### 4. 🟡 Medium

This prints `8 5`. Add ONE line so it prints `8 8`.

Starting code:

```python
a = 5
b = a
a = 8
print(a, b)
```

<details><summary>One possible answer</summary>

```python
a = 5
b = a
a = 8
b = a
print(a, b)
```

Output:

```
8 8
```

</details>

### 5. 🟡 Medium

Swap the values, so it prints `coffee tea`. Hint: use a third tag, `temp`.

Starting code:

```python
a = "tea"
b = "coffee"
# your lines here
print(a, b)
```

<details><summary>One possible answer</summary>

```python
a = "tea"
b = "coffee"
temp = a
a = b
b = temp
print(a, b)
```

Output:

```
coffee tea
```

</details>

### 6. 🟡 Medium

Store a first name and a last name in two variables. Print the full name using `+` and a space.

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

### 7. 🔴 Challenge

A box holds 12 pencils and you have 5 boxes. Use variables `per_box` and `boxes`, store the total in `total`, and print it.

<details><summary>One possible answer</summary>

```python
per_box = 12
boxes = 5
total = per_box * boxes
print(total)
```

Output:

```
60
```

</details>

### 8. 🔴 Challenge

Predict first, then run. Draw the tags and objects on paper to check your answer.

Starting code:

```python
a = 7
b = a
c = b
b = 9
print(a, b, c)
```

<details><summary>One possible answer</summary>

```python
a = 7
b = a
c = b
b = 9
print(a, b, c)
```

Output:

```
7 9 7
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
