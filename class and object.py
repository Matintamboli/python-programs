##class add:
##    def fun(id,name):
##        no1=20
##        no2=30
##        x=no1+no2
##        print(x)
##
##obj=add        
##obj.fun()    

#------------------------------------------------------------------------------------------------------------------------------------
class add:
    def fun(id,name):
        print(id, "  ", name)

id=1 #static input
name= "AA"
#id= int(input("Enter Id")) #dynamic input
#name=input("Enter name") #user input
obj=add        
obj.fun(id,name)
##obj.fun(22,"BB")
