num1 = int(input("Enter Num1: "))
num2 = int(input("Enter Num2: "))
num3 = int(input("Enter Num3: "))
if num1 > num2 and num1 > num3:
    print("Num1 is greater")
elif num2 > num3 and num2 > num1:
    print("Num2 is greater")
else:
    print("Num3 is greater")