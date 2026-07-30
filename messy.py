result = 1
i = 1
bad = False
state = "read"
n = None

while True:
    if state == "read":
        raw = input("Enter a number: ")
        j = 0
        digits = ""
        while j < len(raw):
            ch = raw[j]
            if ch == " ":
                j += 1
                continue
            if ch < "0" or ch > "9":
                bad = True
                state = "end"
                break
            digits = digits + ch
            j += 1
        if bad:
            continue
        if digits == "":
            bad = True
            state = "end"
            continue
        n = int(digits)
        state = "check"
        continue
    elif state == "check":
        if n == 0 or n == 1:
            result = 1
            state = "end"
            continue
        state = "loop"
        continue
    elif state == "loop":
        if i > n:
            state = "end"
            continue
        if i == 1:
            i += 1
            continue
        result = result * i
        i += 1
        continue
    elif state == "end":
        break

if bad:
    print("Invalid input")
else:
    print("Factorial of", n, "is", result)