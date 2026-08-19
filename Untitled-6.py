print("Welcome to domino's pizza")
size = input("Enter the size you desire to eat...S M L")
add_peperoni = input("would you like perperoni?? Yes or No")
extra_cheese = input("Would you like extra cheese?Yes or No")
bill=0
if size == "S":
    bill+= 15
elif size == "M":
    bill += 20
else:
     bill +=25
     
if add_peperoni == "yes":
    if size =="S":
        bill +=2
    else:
        bill +=3
        
if extra_cheese =="yes":
    bill +=1
print(f"your final bill is ${bill}")