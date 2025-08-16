# Prime number

num = int(input("Enter a number: "))
check = True     # Flag set to default value "TRUE" if number is not prime then this flag is set to "FALSE"

if num > 1:  # to check if the entered number is greater than 1
    for i in range(2,num):      # loop to iterate over number from 2 to num-1
        if num % i == 0:        # check if the entered number is completely divisible by any number less than the entered number
            print(f"{num} is not a prime number")   # If number is completely divided then print the message
            check = False               # and set the flag to False
            break

# if number is prime i.e. not divided by any number in the above for loop then
# print the message that the entered number is prime
if check:
    print(f"{num} is a prime number")
