row = int(input("Enter the row of triange: "))
number=1
for i in range(1,row+1):
    for j in range(i):
        print(number,end=" ")
        number+=1
    print()