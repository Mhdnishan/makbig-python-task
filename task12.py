 ## Write a Python program that:
##	Takes a number n as input
##   Uses a for loop to calculate the sum of numbers from 1 to n
##	Prints the result

def sum():
    num=int(input("enter a number"))
    total=0
    for i in range(1,num+1):
        total+=i
    return total
print(sum())