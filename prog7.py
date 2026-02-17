value=[]
grade=value.append(input("Enter a grade1: "))
val2=value.append(input("Enter a grade2: "))
val3=value.append(input("Enter a grade3: "))
val4=value.append(input("Enter a grade4: "))
val5=value.append(input("Enter a grade5: "))
print("The list is: ",value)

print("Total distinct grade is: ",len(set(value)), set(value))
