def isPrime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

a, b = map(int, input().split())
count = 0

for n in range(a, b + 1):
    if isPrime(n):
        count += 1

print("Prime Count =", count)
