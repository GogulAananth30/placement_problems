s = input("Enter Roman number: ")

symbols = ["I", "V", "X", "L", "C", "D", "M"]
values = [1, 5, 10, 50, 100, 500, 1000]

result = 0

for i in range(len(s)):

    current = values[symbols.index(s[i])]

    if i + 1 < len(s) and current < values[symbols.index(s[i+1])]:
        result = result - current
    else:
        result = result + current
print("Integer:", result)