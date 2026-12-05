def m(a,b):
    print("Uncodemy")
    print(a+b)
m(10,20)


#WAP to define a function for sum, difference, multiplication and division
def arithmetic(a,b):
    print("Sum:", a+b)
    print("Difference:", a-b)
    print("Multiplication:", a*b)
    print("Division:", a/b)
arithmetic(30,5)

# WAP to print the even number from a range by defining functions
def even(s,e):
    for i in range(s,e+1):
        if i%2 == 0:
            print(i, end=" ")
even(1,10)
print()
        


#1. Write a Python function to find the maximum of three numbers.
def maxnum(a,b,c):
    if a > b and a > c:
        print("A is Greater")
    elif b > c and b > a:
        print("B is Greater")
    else:
        print("C is Greater")
maxnum(10,40,20)


#2. Write a Python function to sum all the numbers in a list.
def sumlist(numbers):
    sum = 0
    for i in numbers:
        sum = sum + i
    print(sum)
sumlist([1,2,3,4,5])

#3. Write a Python function to multiply all the numbers in a list.
def mullist(numbers):
    mul = 1
    for i in numbers:
        mul = mul * i
    print(mul)
mullist([1,2,3,4,5])

#4. Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact * i
    print(fact)
factorial(6)

#5. Write a Python program to print the even numbers from a given list.
def evenlist(numbers):
    for i in numbers:
        if i%2 == 0:
            print(i, end=" ")
evenlist([2,3,4,8,9,10,22])