
print("Welcome to FIZZBUZZ game")
total =0
for i in range(1,101):
    if i%3==0 and i%5==0:
        print("FizzBuzz")
    elif i % 5==0:
        print("buzz")
    elif i%3==0:
        print("Fizz")
    else:
        print(i)
#logic is that once the if statement is found in the terminal it'll neglect the elif statemnets
#therfore if i%3==0 and i%5==0: is used at if statement

