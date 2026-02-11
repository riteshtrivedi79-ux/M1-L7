marks_1=int(input("enter the marks of 1st subject"))
marks_2=int(input("enter the marks of 2nd subject"))
marks_3=int(input("enter the marks of 3rd subject"))
marks_4=int(input("enter the marks of 4th subject"))
marks_5=int(input("enter the marks of 5th subject"))
average=(marks_1+marks_2+marks_3+marks_4+marks_5)/5
print("the average of your marks is", average)
if average>=91 and average<=100 :
    print("yout grade is A1")
elif average >=81 and average <=90 :
    print("your grade is A2")
elif average >=71 and average <=81 :
    print("your grade is b1")
elif average >=61 and average <=70 :
    print("your grade is b2")
elif average >=51 and average <=60 :
    print("your grade is c")
elif average >=41 and average <=50 :
    print("your grade is d")
else :
    print("you are failed")