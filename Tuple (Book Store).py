booknm=()
bookprice=()
total=0
n = int(input("Enter no of books u want to buy: "))
for i in range(n):
    booknm= input("Book name:  ")
    bookprice=int(input("Price is : "))
    total+=bookprice
print("Total cost of book:  ",total)
print("*******************************************************************")

booknm=()
bookprice=()
total=0
n = int(input("Enter no of books u want to buy: "))
for i in range(n):
    booknm= input("Book name:  ")
    bookprice=int(input("Price is : "))
    total+=bookprice
print("Total cost of book:  ",total)
if (total>=200 and total<=1000):
        dis=total*5/100
        total-=dis
        print("You got discount of Rs: ", dis,"\nPayable amount is: " ,total)
elif(total>=1000 and total<=2000):
        dis=total*10/100
        total-=dis
        print("You got discount of Rs: ", dis, "\nPayable amount is: " ,total)
else:
        print("Sorry ! No discont on ",total)
