# Create a file and write content given by the user 
f = open("notes.txt", "w") 
f.write(input("Enter a line to write : ") + "\n") 
f.close() 
  
# Append one more line 
f = open("notes.txt", "a") 
f.write(input("Enter a line to append: ") + "\n") 
f.close()
f = open("notes.txt", "r") 
content = f.read() 
f.close() 
print("\n--- File Content ---") 
print(content) 
  
# Count characters, words and lines 
print("Number of characters:", len(content)) 
print("Number of words     :", len(content.split())) 
print("Number of lines     :", len(content.splitlines())) 