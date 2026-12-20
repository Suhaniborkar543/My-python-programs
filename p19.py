f = open("notes.txt", "r") 
data = f.read() 
f.close() 
  
# Write the same content into a new file 
f = open("notes_copy.txt", "w") 
f.write(data) 
f.close() 
  
# Read both files back 
original = open("notes.txt", "r").read() 
copied   = open("notes_copy.txt", "r").read() 
  
# Verify both are same 
if original == copied:
      print("Both files have the SAME content.") 
else: 
    print("The files are DIFFERENT.") 
  
print("\n--- Source file ---") 
print(original) 
print("--- Copied file ---") 
print(copied) 
  
print("Size of source file :", os.path.getsize("notes.txt"), "bytes") 
print("Size of copied file :", os.path.getsize("notes_copy.txt"), "bytes")