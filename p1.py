name = input("Enter Student Name: ")
usn = input("Enter USN: ")
m1 = float(input("Enter marks in Course 1: "))
m2 = float(input("Enter marks in Course 2: "))
m3 = float(input("Enter marks in Course 3: "))
total = m1 + m2 + m3
average = total / 3
print("\n--- Student Details ---")
print("Name\t:", name)
print("USN \t:", usn)
print("Total :", total)
print("Average :", average)