a = lambda x,y,z : print(x+y-z)
a(2,40,5)

#Write a Python program to sort tuples using Lambda.
tup = (1,3,6,2,5)
tup_sort = lambda x : sorted(x)
print(tup_sort(tup))

#Write a Python program to square and cube every number in a given list of integers using Lambda
numbers = [1,2,3,4,5]
squares = list(map(lambda x: x**2 , numbers))
cube = list(map(lambda x: x**3, numbers))
print(squares)
print(cube)

#Write a Python program to count the even and odd numbers in a given list of integers using Lambda.

numbers=[1,2,3,4,5]
even_count = list(filter(lambda x:x%2==0, numbers))
odd_count = list(filter(lambda x:x%2!=0, numbers))
print(even_count)
print(odd_count)


# Python Program to Add Two Lists Using Map and Lambda
list1=[1,2,3,4,5]
list2=[2,3,4,5,6]
sum = list(map(lambda x,y : x+y, list1, list2))
print(sum)