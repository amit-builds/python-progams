limit=int(input("Enter the number limit: "))
print("Reversed order are: ")
# for i in range(limit, 0,-1):
#     print(i)
# Method 2 using while loop
counter=limit
while counter>0:
    print(counter)
    counter-=1

