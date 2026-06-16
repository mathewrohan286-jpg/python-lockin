word=input("Enter the word: ")
count={}
for ch in word:
  if ch in count:
    count[ch]+=1
  else:
    count[ch]=1

for ch in count:
  if count[ch] > 1:
    print(ch)
