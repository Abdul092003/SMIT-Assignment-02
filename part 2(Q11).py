num = 1
sum_even = 0
sum_odd = 0
while num <= 50:
    if num % 2 == 0:
        sum_even +=num
    else:
        sum_odd +=num
    num += 1
print("Sum of even numbers from 1 to 50:", sum_even)
print("Sum of odd numbers from 1 to 50:", sum_odd)
