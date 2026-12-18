def isPalindrome(n):
    return str(n) == str(n)[::-1]

n = int(input())
print("Palindrome" if isPalindrome(n) else "Not Palindrome")
