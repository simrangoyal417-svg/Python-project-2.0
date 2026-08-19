print("welcome to roller coaster")
height = int(input("enter your height in cm:"))
age = int(input("Enter your age :"))
bill=0

if height >=120:
    if age <12:
        bill=5
        print("minor tickets is 5$")
    elif age <=18:
      bill=7
      print("student tikcet is 7$")
    elif age <=45: 
        bill=12
        print("oops!,you come under adult ,your fare is 12$")  
    else:
        bill=0
        print(f"As you come under midlife category,your bill is on us.You enjoy!your bill is ${bill}")
        
photo=input("Do you want a photo taken?Y or N")
 
if photo =="Yes":
     bill+=3
     print(f"your total bill now is {bill}$")
     
else:
    print ("you need to increase your height,better luck next time")
    
    
print("Next please")
