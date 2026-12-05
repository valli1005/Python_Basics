a = {"Name" : "Valli", "Age": 30}
print(a)
a["Name"] = "Valli Mayil"
print(a)
a["Location"] = "Chennai"
print(a)
del a["Age"]
print(a)

#Exercise 2: Dictionary Operations
a["Course"] = "Python Playwright"
print(a)
a["Age"] = 32
print(a)
a["Age"] = a["Age"] - 2
print(a)

#Exercise 3: Dictionary from Two Lists

names = ["Alice" , "Bob" , "Charlie"]
marks = [95 , 78 , 82]
mark_dict = {name : mark for name, mark in zip(names, marks)}
print(mark_dict)

#Exercise 4: Clear Dictionary
print(a)
a.clear()
print(a)

#Exercise 5: Merge Dictionaries
a = {"Name" : "Valli", "Age" : 30}
b = {'Location' : 'Chennai', 'Course' : 'Python Playwright'}
a.update(b)
print(a)

#Exercise 6: Access Nested Dictionary
nest_dict = {"Name" : "Valli", "Details" : {"Age" : 30 , "Location" : "Chennai"}}
print(nest_dict)
print(nest_dict["Details"]["Location"])


#Exercise 7: Access ‘history’ Key From a Nested Dictionary
student = {"Name" : "Valli", "Marks" : {"Maths" : 100 , "Science" : 76, "History" : 85, "English" : 90}}
print(student["Marks"]["History"])

#Exercise 8: Initialize Dictionary with Default Values  
subjects = ["English" , "Maths" , "Science", "History"]
marks = 50
a = dict.fromkeys(subjects, marks)
print(a)

#Exercise 9: Rename a Key of Dictionary
nest_dict1 = {"Name" : "Valli", "Details" : {"Age" : 30 , "Location" : "Chennai"}}
nest_dict1["fname"] = nest_dict1.pop("Name")
print(nest_dict1)

#Exercise 10: Delete a List of Keys
a = {'Name': 'Valli', 'Age': 30, 'Location': 'Chennai', 'Course': 'Python Playwright'}
list1 = ["Age" , "Course"]
for i in list1:
    a.pop(i)
print(a)