#Return Type
# Recursion [function to function]
def fun(no):
    if no ==1:
        return 1
    else:
        return no + fun(no-1)
print(fun(5))

#-----------------------------------------------------------------------------------------------

def bio(id,name,mark):
    id=int(input("Teri id bol: "))
    name = input("Tera naam bol be:  ")
    mark = int(input("Tere marks bol: "))
    print("Name  : ",n,"\nID : ",id,"\nMark : ",m)
bio(id,name,mark)


