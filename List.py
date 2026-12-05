#Exercise 1. Perform Basic List Operations
a = [11,11,11.5,"Uncodemy",True]
#                01234567
#    0  1  2     3          4
print(a)
print(a[2])
print(a[3][3])
print(a[1:4])
print(len(a))


b = [2,3,4,5,6]

d=b.copy()
print(d) #Exercise 9. Create a Copy of a List

b.reverse() #Exercise 7. Reverse a List
print(b)
#Exercise 5. Calculate the Product of All Elements
product = 1

for i in b:
    product *= i

print(product)

Average = sum(b)/len(b)
print(Average) #Exercise 3. Sum and Average of All Numbers in a List

#Exercise 4. Find Maximum and Minimum from List
c = [4,2,5,1,3]
print("Min value:", min(c))
print("Max value:", max(c))
c.sort() #Exercise 8. Sort a List of Numbers
print(c)
print("Min value from list", c[0])
print("Max value from list", c[len(c)-1])


#Exercise 2. Perform List Manipulation
squares = [x**2 for x in range (5)]
print(squares)

#Exercise 6. Count Even and Odd Numbers
eventcount = 0
oddcount = 0
for i in c:
    if i%2 == 0:
        eventcount+=1
    else:
        oddcount+=1
print("EvenCount", eventcount)
print("OddCount", oddcount)

#Exercise 10. Combine Two Lists
Combine=a+b
print(Combine)  


#Access the third element of a list
ele = [11,11,11.5,"Uncodemy",True]
print(ele[2])
#List Length: Print the total number of items
print(len(ele))
print(ele)
#Change Element: Change the second element of a list to 200 and print the updated list.
ele[2] = 200
print(ele)
#Append Element: Add 600 at the end of a list and print the new list.
ele.append(600)
print(ele)
#Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
ele.insert(2,300)
print(ele)
#Remove Element (by value): Remove 600 from the list and print the list.
ele.remove(600)
print(ele)
#Remove Element (by index): Remove the element at index 0 from the list print the list.
ele.pop(0)
print(ele)