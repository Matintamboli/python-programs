# Nested if to set multi conditions, and check all conditions at a time,
a = int(input("Enter Value:  "))
if (a%2==0):
    print( "%d is divisible by 2" %a)
    if (a%5==0):
        print("%a is divisible by 5" %a)
    else:
            print("%d is not divisible by 5" %a)
else:
    if(a%3==0):
        print("%d is divisible by 3" %a)
    else:
        print(a,"is  not divisible by 3")
