print("Welcome to Treasure island")
print("Your mission is to find the treasure")
print("youre now on a cross road")
game = input("Do you wanna go left or right?:").lower()
if game =="left":
    game_1=input("you've come acoss a river.Do you wanna swim or wait?:").lower()
    if game_1=="wait":
        game_2 = input("you've arrived at the island unharmed...Now you come across three doors indicating colors..Red,blue and green.Which one would you like to choose?").lower()
        if game_2 =="Yellow":
            print("You are the chosen one....congrants you won the treasure!!!!!")
        else:
            print("you chose the wrong door which had lions..you've got eaten by them!!")
    else:
        print("you chose to swim..you've eaten by the crocodiles..game over")
else:
    print("You fell into a deep hole...Game over!!!")


