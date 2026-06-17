#Conditional Throw AND,OR,NOT ernary Operator
#1.AND: All conditions must be true even one false we make the hole com=ndiion false
#synax: if condition_A and condition_B and condion_C
#example:

cgpa = float(input())
backlogs = int(input())
attendance = float(input())

if cgpa >= 7.5 and backlogs == 0 and attendance >= 75:
    print("Eligible for campus drive")
else:
    print("one or more criteria not met")