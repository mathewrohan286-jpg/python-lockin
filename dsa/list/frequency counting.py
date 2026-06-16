nums=[1,2,2,3,2]
checked=[]
for num in nums:
  if num not in checked:
    count=0

    for item in nums:
      if item==num:
        count+=1

    print(num,"->",count)
    checked.append(num)
