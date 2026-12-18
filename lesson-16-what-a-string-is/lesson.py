# Lesson 16: What a string really is
# A sequence of characters, in order. Every character counts, even spaces.

print(len("hello world"))     # 11 (the space counts)
print(len(""))                # 0
print('hi', "hi")             # single or double quotes: the same
print("It's")                 # a quote inside? use the other kind outside
print('She said "hi"')
print("Hi\nthere")            # \n starts a new line
print("""Line one
Line two""")                   # triple quotes: many lines
print("Py" + "thon")          # + joins
print("ha" * 3 + "!")         # * repeats -> hahaha!
print("cat" in "concatenate") # True

# A quote that ends the string too early is a SyntaxError. Remove the # to see it:
# print('It's')
