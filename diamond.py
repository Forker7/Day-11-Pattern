row = int(input("Ebnter the number of rows in pyramid: "))
space = row-1

for i in range(1,row):
    for j in range(1,space+1):
        print(" ",end="")
        
    space -= 1

    for j in range(2*i-1):
        print("*", end="")

    print()