#Exercise 1: Basic Set Operations
a = {0, 1, 2, 12, 12, 12.5, "Uncodemy", True, False}
print(a)
print(len(a))
a.add(40)
print(a)
a.remove(12)
print(a)
print(len(a))

#Exercise 2: Clear All Elements
a.clear()
print(a)

#Exercise 3: Find the Length of a Set
print(len(a))
#a.add(40)
#print(len(a))
#Exercise 4: Check if a Set is Empty
if (len(a) == 0):
    print("Set is empty")
else:
    print("Set is not empty")

#Exercise 5: Union of Sets
set1 = {1,2,3,4,6}
set2 = {2,3,4,5}
union_set = set1 | set2
print(union_set)

#Exercise 6: Intersection of Sets
intersection_set = set1 & set2
print(intersection_set)

#Exercise 7: Difference of Sets
difference_set = set1 - set2
print(difference_set)

#Exercise 8: Symmetric Difference
symmetric_set = set1 ^ set2
print(symmetric_set)

#Exercise 9: Find Max and Min
print("Maximum:" , max(set1))
print("Minimum:" , min(set2))

#Exercise 10: Sum of Set Elements
print(sum(set1))