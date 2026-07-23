##t = (11,35.3,'aa',33,'bb')
##print(t)
##
##x=t[2:]
##print(x)
##
##x=t[:4]
##print(x)
##
##x=t[-2:]
##print(x)
##
##x=t[:-4] 
##print(x)
##
##x=t[-5:-2]
##print(x)
##
##x=t[-2:-5]
##print(x)


##def cmp(a, b):
##    return (a>b)-(a<b)
##t1=(1,2,3)
##t2=(1,2,3,4)
##print(cmp(t1,t2))
##print(max(t1,t2))
##print(min(t1,t2))


##t1= ('aa','bb','cc')       #int is not accepteble here for appending and comma is needed
##t2=('dd',)
##t1+=t2
##print(t1)

##t1= ('aa','bb','cc')
##y = list(t1)
##y.append("dd")
##t1=tuple(y)
##print(t1)
##print("************************")
##
##y.insert(2,22)
##t1=tuple(y)
##print(t1)


##t1= ('aa','bb','cc')
##y = list(t1)
##y.pop()
##t1=tuple(y)
##print(t1)
##y.remove('bb')
##t1=tuple(y)
##print(t1)
##
##
##t1= ('aa','bb','cc')
##y = t1.count('bb')
##print(y)
##y=t1.index('bb')
##print(y)
##
##print(dir(tuple))


##no()
##for no in range (2):
##   no =int(input("Enter the numbers :"))
##   print(no)

##dishnm=()
##price=()
##quantity=()
##total=0
##n = int(input("Enter no of dishes"))
##for i in range(n):
##    dishnm= input("Order your food:")
##    price=int(input("Price is :"))
##    quantity=int(input("Quantity ,how much u want:"))
##    amt=price*quantity
##    print("Your order :",dishnm,"\nPrice:",price,"\nQuantity:",quantity,"\nTotal amount:",amt)
##    total+=amt
##
##print("Total amount to pay:",total)


sub=()
tot=0
per=0
subs=["DS","M3","CAO","DMS","JAVA"]
for i in range (5+1):
    sub=int(input(f"Enter  {subs[i]} subject marks:"))
    tot+=sub
print("All subjects marks:",tot)
per = tot*100/500
print("Percentage:",per)
   
