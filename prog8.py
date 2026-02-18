data={}
limit=int(input("Enter the number of entries: "))
for i in range(limit):
    key=input("Enter your name: ")
    value=input("Enter your grade: ")
    data[key]=value
print("Grades with students name: ",data)