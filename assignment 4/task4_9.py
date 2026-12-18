def isArmstrong(n):
    total = 0
    for digit in str(n):
        total += int(digit) ** 3
    return total == n

for n in range(100, 1000):
    if isArmstrong(n):
        print(n, end=' ')
