
temp = input("Enter the temperature: ")

isFahrenheit = temp.upper().find("F",0,1) == 0
isCelsius = temp.upper().find("C",0,1) == 0

temperature = float(temp[1:len(temp)])

if isFahrenheit:
  celsius = (temperature -32) * 5 / 9
  print(f"{temperature} F = {celsius:.2f} C")
elif isCelsius:
  fahrenheit = (temperature * 9 / 5 ) + 32
  print(f"{temperature} C = {fahrenheit:.2f} F")
else:
  print("Please enter the valid info.")
