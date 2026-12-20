while True:
 print("\n----- MENU -----")
 print("1. Check Even or Odd")
 print("2. Find Largest of Three Numbers")
 print("3. Generate Multiplication Table")
 print("4. Display Prime Numbers within a Range")
 print("5. Exit")

 choice = int(input("Enter your choice: ")) 

 if choice == 1: 
        num = int(input("Enter a number: ")) 
        if num % 2 == 0: 
            print(num, "is Even") 
        else: 
            print(num, "is Odd") 
  
 elif choice == 2: 
        a = int(input("Enter first number: ")) 
        b = int(input("Enter second number: ")) 
        c = int(input("Enter third number: ")) 
        largest = max(a, b, c) 
        print("Largest number is:", largest) 
  
 
 elif choice == 3: 
        num = int(input("Enter a number: ")) 
        print("Multiplication Table of", num) 
        for i in range(1, 11): 
            print(num, "x", i, "=", num * i) 
  
 elif choice == 4: 
        start = int(input("Enter starting range: ")) 
        end = int(input("Enter ending range: ")) 
        print("Prime numbers between", start, "and", end, "are:") 
        for num in range(start, end + 1): 
            if num > 1: 
                for i in range(2, num): 
                    if num % i == 0: 
                        break 
                else: 
                    print(num, end=" ") 
        print() 
  
 elif choice == 5: 
        print("Exiting the program...") 
        break 
  
 else: 
        print("Invalid choice! Please try again.")