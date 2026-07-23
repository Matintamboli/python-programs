##d = { }
##n =int(input("Enter range :"))
##for i in range(n):
##    d["id"] = int(input("Enter id : "))
##    d["name"] = (input("Enter name : "))
##    print(d["id"], "   ",d["name"])

##
##d ={ }
##n =int(input("Enter range :"))
##for i in range(n):
##    d["a"] = int(input("Enter 1st number : "))
##    d["b"] = int(input("Enter 2nd number : "))
##    d["c"] = int(input("Enter 3rd number : "))
##    if(d["a"]>=d["b"] and d["a"]>d["c"]):
##        print("Greater a : { }".format(d["a"]))
##    elif(d["b"]>=d["a"] and d["b"]>d["c"]):
##        print("Greater b : { }".format(d["b"]))
##    else :
##        print(" Greater c : { }".format(d["c"]))


##d ={ }
##n =int(input("Enter range :"))
##for i in range(n):
####    d["a"] = int(input("Enter 1st number : "))
####    d["b"] = int(input("Enter 2nd number : "))
####    d["c"] = int(input("Enter 3rd number : "))
##    if(d["a"]>=d["b"] and d["a"]>d["c"]):
##        print("Greater a : { }".format(d["a"]))
##    elif(d["b"]>=d["a"] and d["b"]>d["c"]):
##        print("Greater b : { }".format(d["b"]))
##    else :
##        print(" Greater c : { }".format(d["c"]))


d = { }
total=0
n = int(input("Enter No. of products: "))
for i in range(n):
    d["name"]= input("Name:  ")
    name = d["name"]
    d["price"]=int(input("Price: "))
    d["quantity"]=int(input(f"Quantity of {name}: "))
    total+=d["price"] * d["quantity"]
print("Total:  ",total)
        
    
