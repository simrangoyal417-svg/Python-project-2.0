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
        print(f"you chose:\n{rock}")
elif user_choice==1:
     print(f"you chose:\n{paper}")
else:
    print(f"you chose:\n{SCISSORS}")
if computers_choice ==0:
        print(f"computer chose:\n {rock}")
elif computers_choice==1:
     print(f"computer chose:\n {paper}")
else:
    print(f"computer chose :\n{SCISSORS}")
    
if user_choice == 0 and computers_choice == 2:
    print("You won")
elif computers_choice > user_choice:
    print("You loose")
elif user_choice > computers_choice:
    print("you won")
else:
    print("YOu've entered an invalid number")