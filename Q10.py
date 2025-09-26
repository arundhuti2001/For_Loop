#Count Occurrences of each Character in a string
word = "Programming"
charCount = {}

for char in word:
    if char in charCount:
        charCount[char] += 1
    else:
        charCount[char] = 1
#print(charCount)
for char, count in charCount.items():
    print(char + ':', count)