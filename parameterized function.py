
num=int(input("Enter No:  "))
def fun(num):
    sum=0
    temp=num
    while temp>0:
        digit = temp % 10
        sum+= digit **3
        temp //=10
    if num == sum:
       print(num, "It is a armstrong number")
    else:
        print(num,"It is not a armstong number")


fun(num)                
            
    
