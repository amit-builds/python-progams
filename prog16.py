num=int(input("Enter the number for which multiplication you want: "))
print("Multilplication is:")
def multi(num):
    for i in range(1, 11):
        print(num," * ",i," = ",num*i)
    return -1
multi(num)