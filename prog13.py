num=int(input("Enter the number for which, the factorial you want: "))
counter=1
fact=1
while counter<=num:
    fact=fact*counter
    counter+=1
print("The factorial is: ",fact)    