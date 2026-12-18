s = input().lower()
vowels = "aeiou"
count = 0
for ch in s:
    if ch.isalpha() and ch not in vowels:
        count += 1
print("Consonants =", count)
