def printInvertedPyramid(n):
    for i in range(n):
        print(' ' * i + '*' * (2 * (n - i) - 1))

n = int(input())
printInvertedPyramid(n)
