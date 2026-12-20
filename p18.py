# read()  - reads the entire file as one string 
f = open("notes.txt", "r") 
print("Using read():") 
print(f.read()) 
f.close() 
  
# readline() - reads only the first line 
f = open("notes.txt", "r") 
print("Using readline():") 
print(f.readline()) 
f.close() 
  
# readlines() - reads all lines into a list 
f = open("notes.txt", "r") 
print("Using readlines():") 
print(f.readlines()) 
f.close() 
f = open("notes.txt", "r") 
print("\nLine by line with numbers:") 
line_no = 1 
for line in f: 
    print(line_no, ":", line.strip()) 
    line_no = line_no + 1 
f.close()