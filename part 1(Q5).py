user_age = int(input("Enter your age: "))
if user_age < 18:
    print("He is Minor")
elif user_age > 18 and user_age < 60:
    print("He is adult")
else:
    print("He is Senior")
