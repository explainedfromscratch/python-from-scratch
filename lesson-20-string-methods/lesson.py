# Lesson 20: Essential string methods
# A method is called with a dot and gives back a NEW value.

s = "Hello World"
print(s.upper(), s.lower(), s.title())   # HELLO WORLD hello world Hello World
print("[" + "  hi  ".strip() + "]")       # [hi]
print("a,b,c".split(","))                 # ['a', 'b', 'c']  (a list: lesson 36)
print("I love Python".split())            # ['I', 'love', 'Python']
print("-".join("abc"))                    # a-b-c  (join is called on the glue)
print("I like cats".replace("cats", "dogs"))
print("report.pdf".endswith(".pdf"))      # True
print("Python".startswith("Py"))          # True
print("banana".count("a"))                # 3
print("cat".find("z"), "cat".find("t"))   # -1 2

name = "  ASHA sharma "
print(name.strip().title())               # Asha Sharma (methods can chain)

# index() crashes when the text is missing. Remove the # to see the ValueError:
# print("cat".index("z"))
