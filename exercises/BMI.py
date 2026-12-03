# BMI calculator
# input your height and weight
weight = float(input("Enter your weight in KG: "))
height = float(input("Enter your height in meters: "))

BMI= weight / (height ** 2)

print(f"Your Body Mass Index is {BMI:.1f}\n")
print("-" * 50)

if BMI < 18.5:
  print("You are underweight.")
elif 18.5 < BMI < 25:
  print("You are just fine.")
elif 25 < BMI < 29.9:
  print("You are overweight.")
elif BMI > 30.0:
  print("You have an obesity.")
else:
  print("Try again.")