#Exercise 1: Basic Tuple Operations
#creating tuples
my_tuple = (1,2,3,"apple",True)
print(my_tuple)
#retrieving individual elements using index positions
print(my_tuple[1])
print(my_tuple[1:4])
#measuring their size using len()
print(len(my_tuple))

#Exercise 2: The Trailing Comma
single_tuple = (5,)
print(single_tuple)

#Exercise 3: Tuple Repetition
my_tuple1 = (1,2,3,"apple",True,2,1)
print(my_tuple1 * 2)

#Exercise 4: Tuple Concatenation
my_tuple2 = my_tuple + my_tuple1
print(my_tuple2)

#Exercise 5: Tuple Slicing
print(my_tuple2[:6])
print(my_tuple2[4:7])
print(my_tuple2[::2])
print(my_tuple2[3:])


#Exercise 6: Tuple Reversal
print(my_tuple2[::-1])

#Exercise 7: Counting
print(my_tuple2.count("apple"))

#Exercise 8: Tuple Unpacking
a,b,c = (10, 2.5, "Banana")
print(a)
print(b)
print(c)

#Exercise 9: The Swap Trick
x = 20
y = 10
x,y=y,x
print(x)
print(y)

#Exercise 10: Nested Tuple Access
nested_tuple=(1,2,3,"fruits",("Banana","Apple","Mango"))
print(nested_tuple[4][1])