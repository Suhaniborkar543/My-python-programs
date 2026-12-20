employees = {101: "Anil", 102: "Bhavya", 103: "Chetan"} 
print("Initial  :", employees) 
  
employees[104] = "Deepa"          # add 
print("After add   :", employees) 
  
employees[102] = "Bhavya Rao"     # update 
print("After update:", employees) 
  
del employees[101]                # delete 
print("After delete:", employees) 
  
# search by Employee ID 
eid = int(input("Enter Employee ID to search: ")) 
if eid in employees: 
    print("Employee found :", employees[eid]) 
else: 
    print("Employee ID not found.")