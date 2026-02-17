value=[]
value1=value.append(input("Enter a value1: "))
value2=value.append(input("Enter a value2: "))
value3=value.append(input("Enter a value3: "))
value4=value.append(input("Enter a value4: "))
value5=value.append(input("Enter a value5: "))
print("The list is: ",value)
new_Value=list(reversed(value))
print("The reversed list is: ",new_Value)

if new_Value==value:
    print("The list is palindromic.")
else:    
    print("The list is not palindromic.")