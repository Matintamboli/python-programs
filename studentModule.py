def details():
    name= input("Enter Your Name: ")
    rlno= int(input("Enter Your Roll No. : "))
    Branch= input("Enter Your Branch: ")
    crnyr= int(input("Enter Your persuing Year: "))


per=0
def grades():
    tot=0
    d={}
    for i in range (5):
        d["subject"]= input("Subject's Name : ")
        d["marks"]= int(input("Subject's Marks: "))
        tot+=d["marks"]
        per = tot/5
    print("Your percentages is : ",per)
    print("******************Grades Criteria******************")
    print(" If Your percentage is betwenn 90-100 then you got A+ Grade",
          "\n If Your percentages is between 80-90 then you got A grade",
          "\n If Your percentages is between 60-80 then you got B grade",
          "\n If Your percentages is between 35-60 then you got C grade",
          "\n If Your percentages is Less than 35 then you are Fail",)
    print("***********************************************")
    if(per>=90):
        print("You Got \"A+\" Grade !!!")
    elif(per<90 and per>=80):
        print("You Got \"A\" Grade !!!")
    elif(per<80 and per>=60):
        print("You Got \"B\" Grade !!!")
    elif(per<60 and per>=35):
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







    

    
    
    
