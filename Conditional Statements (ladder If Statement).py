# Nested if to set multi conditions, and check all conditions at a time,
amt = int(input("Enter Amount:  "))
if (amt>=5000 and amt<=10000):
    dis=amt*10/100
    amt-=dis
    print("You got discount of Rs: ", dis,"On Rs:",amt, "\nPayable amount is: " ,c)
elif(amt>=2000 and amt<=5000):
        dis=amt*5/100
        amt-=dis
        print("You got discount of Rs: ", dis, "\nPayable amount is: " ,amt)
else:
        print("Sorry ! No discont on ",amt)
