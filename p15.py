students = {"4MT24EC001": "Rahul", "4MT24EC002": "Divya"} 
print("Initial dictionary :", students) 
  
students["4MT24EC003"] = "Arjun"        # add a new entry 
print("After adding       :", students) 
  
students["4MT24EC001"] = "Rahul Kumar"  # update an existing entry 
print("After updating     :", students) 
  
del students["4MT24EC002"]              # delete an entry 
print("After deleting     :", students) 
  
print("All USNs (keys)    :", list(students.keys())) 
print("All Names (values) :", list(students.values()))