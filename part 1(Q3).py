a = int(input("Enter number 1:"))
b = int(input("Enter number 2:"))
c = int(input("Enter number 3:"))
if a>b and a>c:
    print(f"{a} is greater then {b} and {c}")
elif b>a and b>c:
    print(f"{b} is greater then {a} and {c}")
else:
    print(f"{c} is greater then {a} and {b}")

