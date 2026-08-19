print("welcome to roller coaster")
height = int(input("enter your height in cm:"))
age = int(input("Enter your age :"))
photo = input("Do you want a photo or not.Y or N:")

if height >=120:
    if age <=12:
      if photo == "Y":
          print("congratulations on getting a discount,your total fare is 8$")
      else:
          print("your total is 5$")
    elif age <=18:
        if photo =="Y":
             print("your fare is 10$")
        else:
            print("your total fare is 7$")  
    if photo =="Y":
            print("your total fare is 15$")    
    else:
            print("oops!,you come under adult ,your fare is 12$")
else:
    print ("you need to increase your height,better luck next time")    

print("Next please")
       