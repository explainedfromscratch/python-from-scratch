# Lesson 24: if and else

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-24-if-else/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
done
pass
big
really big
always runs
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
x = 3
if x > 5:
    print("big")
print("done")
```

<details><summary>Answer</summary>

```
done
```

</details>

**Predict 2**

```python
x = 8
if x > 5:
    print("big")
else:
    print("small")
print("done")
```

<details><summary>Answer</summary>

```
big
done
```

</details>

**Predict 3**

```python
x = 3
if x > 5:
    print("big")
print("really big")
print("done")
```

<details><summary>Answer</summary>

```
really big
done
```

</details>

**Predict 4**

```python
n = 7
if n % 2 == 0:
    print("even")
else:
    print("odd")
```

<details><summary>Answer</summary>

```
odd
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print `pass` if `mark = 35` is 40 or more, otherwise print `fail`.

<details><summary>One possible answer</summary>

```python
mark = 35
if mark >= 40:
    print("pass")
else:
    print("fail")
```

Output:

```
fail
```

</details>

### 2. 🟢 Easy

This stops with an IndentationError. Fix it so it prints `yes`.

Starting code:

```python
x = 3
if x > 1:
print("yes")
```

<details><summary>One possible answer</summary>

```python
x = 3
if x > 1:
    print("yes")
```

Output:

```
yes
```

</details>

### 3. 🟢 Easy

Print `even` or `odd` for `n = 14`.

<details><summary>One possible answer</summary>

```python
n = 14
if n % 2 == 0:
    print("even")
else:
    print("odd")
```

Output:

```
even
```

</details>

### 4. 🟡 Medium

Ask for an age. Print `You can vote` for 18 or more, otherwise `Not yet`.

<details><summary>One possible answer</summary>

```python
age = int(input("Age? "))
if age >= 18:
    print("You can vote")
else:
    print("Not yet")
```

_When it asks, type: `20`_

Output:

```
Age? 20
You can vote
```

</details>

### 5. 🟡 Medium

Ask for a password. Print `Welcome` if it is `python123`, otherwise `Wrong password`.

<details><summary>One possible answer</summary>

```python
password = input("Password: ")
if password == "python123":
    print("Welcome")
else:
    print("Wrong password")
```

_When it asks, type: `python123`_

Output:

```
Password: python123
Welcome
```

</details>

### 6. 🟡 Medium

For `t = 31`, print `hot` if it is above 30, otherwise `nice`. Then ALWAYS print `Have a good day`.

<details><summary>One possible answer</summary>

```python
t = 31
if t > 30:
    print("hot")
else:
    print("nice")
print("Have a good day")
```

Output:

```
hot
Have a good day
```

</details>

### 7. 🔴 Challenge

Ask for two whole numbers and print the bigger one, without using `max()`.

<details><summary>One possible answer</summary>

```python
a = int(input("First: "))
b = int(input("Second: "))
if a > b:
    print(a)
else:
    print(b)
```

_When it asks, type: `7`, then `12`_

Output:

```
First: 7
Second: 12
12
```

</details>

### 8. 🔴 Challenge

Ask for a word and print `palindrome` if it reads the same backwards, otherwise `not a palindrome`.

<details><summary>One possible answer</summary>

```python
word = input("Word: ")
if word == word[::-1]:
    print("palindrome")
else:
    print("not a palindrome")
```

_When it asks, type: `level`_

Output:

```
Word: level
palindrome
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
