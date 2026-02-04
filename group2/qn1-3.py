subjects = ["Maths", "Physics", "Chemistry", "Biology", "CS"]
#append is used to change or add an item
(subjects.append("Economics"))
print(subjects)

#insert is used to add an element at a specific index
subjects.insert(1,"Geography")
print(subjects)

#remove is used to omit an item from the list
subjects.remove("Physics")
print(subjects)

#pop removes something randomly from the list
subjects.pop()
print(subjects)

#sort is used to arrange items in ascending order
subjects.sort()
print(subjects)

#reverse is used to arrange items in descending order
subjects.reverse()
print(subjects)