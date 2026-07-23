# call by value
# fabinacci Series
no=int(input("Enter No.:  "))
def fun (no):
    a=0
    b=1
    for i in range (1,no+1):
        c=a+b
        a=b
        b=c
        print(c)
 
fun(no)       
    
