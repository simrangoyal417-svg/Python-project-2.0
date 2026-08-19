print("Welcome to rock paper scissors game")
import random
rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
"""

SCISSORS = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
print(rock + paper + SCISSORS)
user_choice=int(input("Enter 0,1,2 for selecting rock,paper and scissors?").lower())
computers_choice=random.randint(0,2)
if user_choice ==0:
        print(f"you chose:\{rock}")
elif user_choice==1:
     print(f"you chose:\{paper}")
else:
    print(f"you chose:\{SCISSORS}")
if computers_choice ==0:
        print(f"computer chose:\ {rock}")
elif computers_choice==1:
     print(f"computer chose:\ {paper}")
else:
    print(f"computer chose :\{SCISSORS}")




if user_choice == 0 and computers_choice == 0:
    print("due")
elif user_choice == 0 and computers_choice==1:
    print("computer won")
elif user_choice == 0 and computers_choice ==2:
    print("you won")
elif user_choice == 1 and computers_choice==1:
    print ("Due")
elif user_choice == 1 and computers_choice==0:
    print("You won")
elif user_choice == 1 and computers_choice==2:
    print("computer won")
elif user_choice == 2 and computers_choice==0:
    print("computer won")
elif user_choice == 2 and computers_choice==1:
    print("You won")
elif user_choice == 2 and computers_choice==2:
    print("due")
else:
    print("YOu've entered an invalid number")