numbers = [10, 40, 20, 50, 30] 
print("Original list      :", numbers) 
  
numbers.insert(2, 99)          # insert 99 at position (index) 2 
print("After insert       :", numbers) 
  
numbers.remove(50)             # delete the element 50 
print("After deletion     :", numbers) 
  
numbers.sort()                 # sort in ascending order 
print("Sorted (ascending) :", numbers) 
  
numbers.reverse()              # reverse the list 
print("Reversed           :", numbers)