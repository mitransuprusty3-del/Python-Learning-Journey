word=input("enter your word: ")
count = 0
for i in word:
    if i in "aeiou":
        count += 1

print("vowels: ",count)