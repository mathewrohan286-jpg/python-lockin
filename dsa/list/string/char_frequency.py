words="banana"
count={}
for ch in words:
  if ch in count:
    count[ch] +=1
  else:
    count[ch]=1
print(count)



