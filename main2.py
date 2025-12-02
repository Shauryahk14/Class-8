#grade assignment uding logical operator
math = int(input("enter your math marks"))
english = int(input("enter your english marks"))
science = int(input("enter ypur science marks"))
chinese = int(input("enter your chinese marks"))
average = (math + english + science + chinese) / 4
if average >= 85 and average <= 100:
    print("A grade")
elif average >= 75 and average < 85:
    print("B grade")
elif average >= 65 and average < 75:
    print("C grade")
elif average >= 55 and average < 65:
    print("D grade")
else:
    print("F grade")