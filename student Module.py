def details():
    name= input("Enter Your Name: ")
    rlno= int(input("Enter Your Roll No. : "))
    Branch= input("Enter Your Branch: ")
    crnyr= int(input("Enter Your persuing Year: "))

def grades():
    d={}
    d["CAO"]= int(input("Enter Marks:  "))
    d["DS"]= int(input("Enter Marks:  "))
    d["JAVA"]= int(input("Enter Marks:  "))
    d["DMS"]= int(input("Enter Marks:  "))
    d["M3"]= int(input("Enter Marks:  "))
    total= d["CAO"]+d["DS"]+d["JAVA"]+d["DMS"]+d["M3"]/5
    marks=int(input("Percentages: ",total)
    if(marks>=90):
        print("You Got \"A+\" Grade !!!")
    elif(marks<90 and marks>=80):
        print("You Got \"A\" Grade !!!")
    elif(marks<80 and marks>=60):
        print("You Got \"B\" Grade !!!")
    elif(marks<60 and marks>=35):
        print("You Got \"C\" Grade !!!")
    else:
        print("Failed !!!")

def attendence():
    print("Total Days in the Year : 365")
    print("Holidays :105")
    print("Academic Days in Year : 260")
    presentDays= int(input("Enter How Many days you present in college:  "))
    per= presentDays/2.6
    if(per>=75):
        print("Allow to attend Exam")
    else:
        print("Not Allowed to attend Exam")







    

    
    
    
