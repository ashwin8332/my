n = 10
a = 0
b = 1
count = 0

while count < n:
    print(a, end="  ")
    next = a + b
    a = b
    b = next
    count += 1
print()
