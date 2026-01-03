#Grade calculator
n=int(input("enter how many students"))
for i in range(n):
    total=0
    name=input("enter the student name")
    s=int(input("enter how many subjects"))
    for j in range(s):
        m=float(input("enter your mark"))
        total+=m
        avg=total/s
        if avg>=90:
            grade="A"
        elif avg>=75:
            grade="B"
        elif avg>=65:
            grade="C"
        elif avg>=55:
            grade="D"
        elif avg>=45:
            grade="E"
        elif avg>=35:
            grade="E2"
        else:
            grade="F"
    print("Name:",name)
    print("Total:",total)
    print("Average:",avg)
    print("Grade:",grade)
    if grade=="F":
        print("Result:**FAIL**")
    else:
        print("Result:PASS")
