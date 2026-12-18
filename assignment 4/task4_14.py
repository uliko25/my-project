def transformDigits(n):
    result = ""
    for digit in str(n):
        d = int(digit)
        if d % 2 == 0:
            result += str(d + 1)
        else:
            result += str(d - 1)
    return result

n = int(input())
print(transformDigits(n))
