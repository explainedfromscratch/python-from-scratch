# Lesson 28: match-case (Python 3.10 or newer)
# match takes one value and runs the FIRST case whose pattern fits it.

cmd = "stop"
match cmd:
    case "go":
        print("going")
    case "stop" | "halt":     # | means or
        print("stopping")
    case _:                   # _ is the wildcard: anything left (like else)
        print("unknown")

day = 6
match day:
    case 6 | 7:
        print("weekend")
    case _:
        print("weekday")

# No case fits and no _? The whole match is skipped.
# A bare name (like "case anything:") captures EVERYTHING,
# so Python refuses cases after it: always use _ at the very end.
