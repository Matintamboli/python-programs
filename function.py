def fun( ):
    no=int(input("Enter Number"))
    if(no>0):
        for i in range(2, int(no/2)+1):
            if(no%i==0):
                print(no, "It is not a prime number")
                break
    else:
                print(no, "It is a prime number")
fun()                
            
    
