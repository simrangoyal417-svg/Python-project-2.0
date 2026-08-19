print("welcome to leap year detector")
leap_year = int(input("Enter the year you want to find wheter it's leap year or not:"))
if leap_year%4 ==0:
    if leap_year%100 !=0:
        print("it's a leap year")
    elif leap_year%400 ==0:
        print("Hooray, it's a leap year") 
    else:
        print("it's not  leap year")
else:        
   print("it's not a leap year")
   
   