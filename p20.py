n = int(input("How many integers? ")) 
values = [] 
for i in range(n): 
    values.append(int(input("Enter integer: "))) 
  
numbers = tuple(values)        # convert list to tuple 
print("Tuple          :", numbers) 
print("Maximum value  :", max(numbers))
n = int(input("How many integers? ")) 
values = [] 
for i in range(n): 
    values.append(int(input("Enter integer: "))) 
  
numbers = tuple(values)        # convert list to tuple 
print("Tuple          :", numbers) 
print("Maximum value  :", max(numbers))
print("Minimum value  :", min(numbers)) 
  
item = int(input("Enter a value to count: ")) 
print("Count          :", numbers.count(item)) 
  
item2 = int(input("Enter a value to find index: ")) 
print("Index          :", numbers.index(item2))