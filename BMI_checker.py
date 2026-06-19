height= float (input("enter height in cm"))
weight= float (input("enter weight in kg"))
BMI= weight/(height/100)**2

print("Your BMI is", BMI)
if BMI <= 18.4:
    print("U are underweight")
elif BMI <= 24.9:
    print("u are healthy")
elif BMI <= 29.9:
    print("u are over weight")
elif BMI <= 34.9:
    print("u are severly overweight ")
elif BMI <= 39.9:
    print("u are obese")
else:
    print("u are severly obese")