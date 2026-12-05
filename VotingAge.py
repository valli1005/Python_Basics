age = int(input("Enter the age: "))
if age >= 21:
    print("Eligible for voting and participating in election")
elif age >= 18 and age <= 21:
    print("only eligible for voting")
else:
    print("Not eligible for both")