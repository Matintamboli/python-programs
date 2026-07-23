##d ={"id":1,"name":"aaa"}
##print(d)
##print(d.get("id"))
##print(d.get("name"))
##d["id2"]=int(input("Enter id : "))
##d["name2"]=input("Enter name: ")
##print(d)
##print(d.get("id2"))
##print(d.get("name2"))

students ={"rollno":1,"name":"aa","per":80}
print(students)
print("Roll no : %d" % students["rollno"])
print("Name   : %s" % students["name"])
print("Percentage: %.2f" % students["per"])
if(students["per"]>=75):
    print("A+")


cube={a:a*a*a for a in range (5)}
print("Cube : ",cube)

sqrt = {a:a*a for a in range (1,5+1)}
print("Square : ",sqrt)


dive ={no :no*no for no in range (10)
       if(no%2==0) }
print("Even : ",dive)




