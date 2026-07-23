laptop=50000
downpayment=20000
remaining=30000
interest=remaining*5/100
t=int(input("Enter No of Months= "))
for i in range (1, t+1):
    monthinterest=interest*i
    totalamount=monthinterest+remaining
    print("Interest for ", i, "months=", monthinterest)
    print("Total Amount after" ,i, "months==", totalamount)
