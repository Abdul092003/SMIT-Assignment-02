temperature = int(input("Enter Temperature: "))
if temperature < 0:
    print("Freezing Temperature")
elif temperature > 0 and temperature < 26:
    print("Moderate Temperature")
else:
    print("Hot Temperature")
