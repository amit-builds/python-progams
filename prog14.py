limit=int(input("Enter the number of limit you want to enter: "))
def total_No(limit):
    total_ele=[]
    for i in range(1,limit+1):
        ele=input("Enter value "+str(i)+": ")
        total_ele.append(ele)
    return total_ele
result=total_No(limit)
print("The list is: ",result)
print("Length is list is: ", len(result))


      