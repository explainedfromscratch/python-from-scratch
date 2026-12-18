# Lesson 29: while Loops

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-29-while-loops/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
3
2
1
Liftoff!
32
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
n = 3
while n > 0:
    print(n)
    n -= 1
print("Liftoff!")
```

<details><summary>Answer</summary>

```
3
2
1
Liftoff!
```

</details>

**Predict 2**

```python
n = 1
while n < 20:
    n = n * 2
print(n)
```

<details><summary>Answer</summary>

```
32
```

</details>

**Predict 3**

```python
n = 3
while n > 10:
    print(n)
print("done")
```

<details><summary>Answer</summary>

```
done
```

</details>

**Predict 4**

```python
n = 10
while n > 0:
    n -= 3
print(n)
```

<details><summary>Answer</summary>

```
-2
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Use a while loop to print the numbers 1 to 5.

<details><summary>One possible answer</summary>

```python
n = 1
while n <= 5:
    print(n)
    n += 1
```

Output:

```
1
2
3
4
5
```

</details>

### 2. 🟢 Easy

Count down from 10 to 1 with a while loop, then print `Go!`.

<details><summary>One possible answer</summary>

```python
n = 10
while n > 0:
    print(n)
    n -= 1
print("Go!")
```

Output:

```
10
9
8
7
6
5
4
3
2
1
Go!
```

</details>

### 3. 🟢 Easy

This loop never ends (it prints 1 forever). Fix it so it prints 1, 2, 3.

Starting code:

```python
n = 1
while n <= 3:
    print(n)
```

<details><summary>One possible answer</summary>

```python
n = 1
while n <= 3:
    print(n)
    n += 1
```

Output:

```
1
2
3
```

</details>

### 4. 🟡 Medium

Start at 1 and keep doubling until the number passes 1000. Print the number and how many rounds it took.

<details><summary>One possible answer</summary>

```python
n = 1
rounds = 0
while n <= 1000:
    n *= 2
    rounds += 1
print(n, rounds)
```

Output:

```
1024 10
```

</details>

### 5. 🟡 Medium

Keep asking for the password until it is `python123`, then print `Welcome!`.

<details><summary>One possible answer</summary>

```python
password = ""
while password != "python123":
    password = input("Password: ")
print("Welcome!")
```

_When it asks, type: `abc`, then `python123`_

Output:

```
Password: abc
Password: python123
Welcome!
```

</details>

### 6. 🟡 Medium

Add up the numbers from 1 to 100 with a while loop.

<details><summary>One possible answer</summary>

```python
n = 1
total = 0
while n <= 100:
    total += n
    n += 1
print(total)
```

Output:

```
5050
```

</details>

### 7. 🔴 Challenge

Keep asking for numbers until the user types 0, then print the total of all the numbers.

<details><summary>One possible answer</summary>

```python
total = 0
n = int(input("Number: "))
while n != 0:
    total += n
    n = int(input("Number: "))
print(total)
```

_When it asks, type: `5`, then `7`, then `3`, then `0`_

Output:

```
Number: 5
Number: 7
Number: 3
Number: 0
15
```

</details>

### 8. 🔴 Challenge

Count the digits of `n = 90210` without turning it into a string (hint: `n // 10` removes the last digit).

<details><summary>One possible answer</summary>

```python
n = 90210
digits = 0
while n > 0:
    n //= 10
    digits += 1
print(digits)
```

Output:

```
5
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
