nums=[4,8,1,6,9,2]
smallest=float('inf')
second_smallest=float('inf')

for num in nums:
  if num < smallest:
      second_smallest=smallest
      smallest=num

  elif num < second_smallest and num!=smallest:
    second_smallest=num

print(second_smallest)