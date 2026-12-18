# Lesson 18: String Slicing

[▶ Open in Colab (no install)](https://colab.research.google.com/github/explainedfromscratch/python-from-scratch/blob/main/lesson-18-string-slicing/lesson.ipynb)

**4 predict questions + 8 problems.** Try each one before you open the answer.

## 1. Run the lesson code
Run `lesson.py`. You should see:

```
Py
thon
Py
thon
hon
Pytho
Pto
nohtyP
thon
pdf
report
```

## 2. Predict the output
Decide what each program prints, then open the answer (or run it).

**Predict 1**

```python
print("Python"[1:4])
```

<details><summary>Answer</summary>

```
yth
```

</details>

**Predict 2**

```python
print("Python"[0:3])
```

<details><summary>Answer</summary>

```
Pyt
```

</details>

**Predict 3**

```python
print("Python"[::-1])
```

<details><summary>Answer</summary>

```
nohtyP
```

</details>

**Predict 4**

```python
word = "Python"
print(word[10:20] + "!")
```

<details><summary>Answer</summary>

```
!
```

</details>

## 3. Practice problems
🟢 Easy · 🟡 Medium · 🔴 Challenge

### 1. 🟢 Easy

Print the first three letters of `"Bangalore"`.

<details><summary>One possible answer</summary>

```python
print("Bangalore"[:3])
```

Output:

```
Ban
```

</details>

### 2. 🟢 Easy

Print `"stressed"` reversed. (You will get a real word!)

<details><summary>One possible answer</summary>

```python
print("stressed"[::-1])
```

Output:

```
desserts
```

</details>

### 3. 🟢 Easy

You want `Pyth`, but this prints `Pyt`. Fix the slice.

Starting code:

```python
print("Python"[0:3])
```

<details><summary>One possible answer</summary>

```python
print("Python"[0:4])
```

Output:

```
Pyth
```

</details>

### 4. 🟡 Medium

A phone number is `phone = "9876543210"`. Print only its last 4 digits.

<details><summary>One possible answer</summary>

```python
phone = "9876543210"
print(phone[-4:])
```

Output:

```
3210
```

</details>

### 5. 🟡 Medium

Print `filename = "photo.jpg"` without its file type: just `photo`.

<details><summary>One possible answer</summary>

```python
filename = "photo.jpg"
print(filename[:-4])
```

Output:

```
photo
```

</details>

### 6. 🟡 Medium

Print every second letter of `"abcdefgh"`, starting with `a`.

<details><summary>One possible answer</summary>

```python
print("abcdefgh"[::2])
```

Output:

```
aceg
```

</details>

### 7. 🔴 Challenge

Is it a palindrome? Print `word = "racecar"` and then `word[::-1]` on the next line. If both lines match, the word reads the same both ways. Try `"python"` too. (In lesson 23 you will let Python compare them for you.)

<details><summary>One possible answer</summary>

```python
word = "racecar"
print(word)
print(word[::-1])
```

Output:

```
racecar
racecar
```

</details>

### 8. 🔴 Challenge

Hide a phone number: print `******` followed by the last 4 digits of `"9876543210"`.

<details><summary>One possible answer</summary>

```python
phone = "9876543210"
print("******" + phone[-4:])
```

Output:

```
******3210
```

</details>

All answers are also in [`solution.py`](solution.py). Yours can be different and still be right, as long as the output matches what the problem asks.

_All outputs checked with Python 3.15.3._
