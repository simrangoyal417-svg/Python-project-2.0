#import random
#coin = random.randint(0,1)
#if coin ==0:
#   print("Heads")
#else:
#    print("tails")
import random
name_random = input("Enter everybody's name seprated by commas")
name_split = name_random.split(",")
name = len(name_split)
payment = random.randint(0,name-1)
person_who_will_pay = name_split[payment]
print(person_who_will_pay+"is ging to pay the bill")

#another method:

name_random = input("Enter everybody's name seprated by commas")
name_split = name_random.split(",")
print(random.choice(name_split))


