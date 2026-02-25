num=int(input("Enter the number for which factorial you want: "))
def fact(num):
    factorial=1
    for i in range(1, num+1):
        factorial=factorial*i
    return factorial 
result=fact(num)   
print("The factorial of " + str(num) + " is: ",result)
