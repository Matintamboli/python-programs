def fun():
    amt= 3500
    pmt=0
    print("Price of bullet is ",amt)
    dp = int(input("Enter  Down payment of bullet : "))
    n=int(input("Enter Number of installment : "))
    ramt=amt-dp
    print("Deducted Amount : ",ramt)
    intst=ramt*5/100
    ramt+=intst
    print("Total Interest on amount : ",intst)
    d = {}
    
    for i in range(n):
        pmt = ramt/n
        interest = intst/n
        d["months"]=input("Installment Month : ")
        month = d["months"]
        print(f"Interest of {month} month installment : ",interest)
        print(f"Your {month} month Installment is %.2f " %pmt)
    totalamt = pmt * n
    print("Gross amount to pay : ",totalamt)

fun() 
    
