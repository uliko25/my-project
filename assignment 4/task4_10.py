def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

a, b = map(int, input().split())
print("GCD =", gcd(a, b))
