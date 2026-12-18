# Lesson 18: String slicing
# word[start:stop] takes characters from start up to, but NOT including, stop.

word = "Python"
print(word[0:2])     # Py
print(word[2:6])     # thon
print(word[:2])      # Py      (no start: from the beginning)
print(word[2:])      # thon    (no stop: to the end)
print(word[-3:])     # hon     (the last three)
print(word[:-1])     # Pytho   (drop the last letter)
print(word[::2])     # Pto     (step 2: every second letter)
print(word[::-1])    # nohtyP  (step -1: backwards)
print(word[2:100])   # thon    (slices never raise IndexError)

filename = "report.pdf"
print(filename[-3:])   # pdf
print(filename[:-4])   # report
