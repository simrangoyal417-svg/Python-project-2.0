print("Welcome to compatibilty test")
name_1 =input("Enter their name? \n").lower()
name_2 =input("What's your name? \n").lower()
compatibilty = name_1 + name_2
t=compatibilty.count("t")
r=compatibilty.count("r")
u=compatibilty.count("u")
e=compatibilty.count("e")
total_1=t + r + u + e
l=compatibilty.count("l")
o=compatibilty.count("O")
v=compatibilty.count("v")
e=compatibilty.count("e")
total_2=l + o + v + e
nice= str(total_1) + str(total_2)
print(nice)
nice_1=int(nice)
if nice_1<10 or nice_1>90:
    print(f"your score is {nice},You go together like coke and mentos")
elif nice_1 >=40 and nice_1 <=50:
    print(f"your score is {nice},you are alright together")
else:
    print(f"your score is {nice}")    

