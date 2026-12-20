def display_list(my_list): 
    print("List contents:") 
    for item in my_list: 
        print("  ", item) 
  
def display_tuple(my_tuple): 
    print("Tuple contents:") 
    for item in my_tuple:
        print("  ", item) 
  
def display_dict(my_dict): 
    print("Dictionary contents:") 
    for key, value in my_dict.items(): 
        print("  ", key, "->", value) 
  
display_list([1, 2, 3]) 
display_tuple(("red", "green", "blue")) 
display_dict({"a": 1, "b": 2})