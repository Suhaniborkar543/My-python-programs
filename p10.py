def simple_interest(principal, rate=5.0, time=1): 
    return (principal * rate * time) / 100

    print("SI (default rate=5% & time=1 yr):", simple_interest(10000)) 
  
 
print("SI (principal=10000, rate=7.5%, time=3 yrs):", 
      simple_interest(10000, 7.5, 3)) 
 
