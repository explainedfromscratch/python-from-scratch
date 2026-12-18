# Lesson 8: Naming Variables (Rules and snake_case)

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-08-naming-variables/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
Asha 90 1
20 30
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
Age = 1
age = 2
print(Age)
```

<details><summary>Answer</summary>

```
1
```

</details>

**Predict 2**

```python
total = 10
Total = 20
total = total + Total
print(total)
```

<details><summary>Answer</summary>

```
30
```

</details>

**Predict 3**

```python
name = "Asha"
Name = "Ravi"
print(name)
```

<details><summary>Answer</summary>

```
Asha
```

</details>

**Predict 4**

```python
x1 = 5
x2 = x1 * 2
print(x2)
```

<details><summary>Answer</summary>

```
10
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

This name starts with a digit. Rename it so the program runs and prints Asha.

Starting code:

```python
2nd_place = "Asha"
print(2nd_place)
```

<details><summary>One possible answer</summary>

```python
first_place = "Asha"
print(first_place)
```

Output:

```
Asha
```

</details>

### 2. 🟢 Easy

This name has a space. Fix it.

Starting code:

```python
my name = "Asha"
print(my name)
```

<details><summary>One possible answer</summary>

```python
my_name = "Asha"
print(my_name)
```

Output:

```
Asha
```

</details>

### 3. 🟢 Easy

This name has a hyphen. Fix it.

Starting code:

```python
my-age = 20
print(my-age)
```

<details><summary>One possible answer</summary>

```python
my_age = 20
print(my_age)
```

Output:

```
20
```

</details>

### 4. 🟡 Medium

`class` is a keyword. Choose a better name so it prints 10A.

Starting code:

```python
class = "10A"
print(class)
```

<details><summary>One possible answer</summary>

```python
class_name = "10A"
print(class_name)
```

Output:

```
10A
```

</details>

### 5. 🟡 Medium

These names work, but aren't Python style. Rename them to snake_case.

Starting code:

```python
firstName = "Asha"
TotalPrice = 499
userage = 20
print(firstName, TotalPrice, userage)
```

<details><summary>One possible answer</summary>

```python
first_name = "Asha"
total_price = 499
user_age = 20
print(first_name, total_price, user_age)
```

Output:

```
Asha 499 20
```

</details>

### 6. 🟡 Medium

This program breaks print. Rename the variable so it prints hi.

Starting code:

```python
print = 5
print("hi")
```

<details><summary>One possible answer</summary>

```python
total = 5
print("hi")
```

Output:

```
hi
```

</details>

### 7. 🔴 Challenge

Fix all 6 broken names, then print all six values with one print.

Starting code:

```python
1st_name = "Asha"
last name = "Rao"
user-age = 20
for = 3
print = "hello"
total price = 499
```

<details><summary>One possible answer</summary>

```python
first_name = "Asha"
last_name = "Rao"
user_age = 20
count = 3
greeting = "hello"
total_price = 499
print(first_name, last_name, user_age, count, greeting, total_price)
```

Output:

```
Asha Rao 20 3 hello 499
```

</details>

### 8. 🔴 Challenge

This works, but the names explain nothing. Rewrite it with names that say what each value is.

Starting code:

```python
a = 120
b = 3
c = a * b
print(c)
```

<details><summary>One possible answer</summary>

```python
price = 120
quantity = 3
total = price * quantity
print(total)
```

Output:

```
360
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
