#BMI COUNT
#under 18.5=underweight
#over 18.5 but below 25=normal
#over 25 but below 30=overweight
#over 30 but below 35=they have obese
#above 35 =they are clinically obese
height = int(input("enter your height"))
weight = int(input("enter your weight"))
bmi = float(weight / (height * height))
print("Your BMI is",bmi)
if bmi < 18.5:
   if bmi >= 18.5:
     print("you're fit...Well done!")
   else:
     print("your're normal")
else:
   print("you're not fit...")

if bmi >= 25:
    if bmi < 30:
        print("youre overweight")
    else:
        print("youre normal")
else:
    print("youre normal")
if bmi >= 30:
    if bmi<=35:
        print("you have obese")
    else:
        print("you are fit")
else:
    print("you are normal")
if bmi>=35:
    print("you have clincally obese ,please ")
      