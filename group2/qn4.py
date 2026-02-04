students = {"Alice":78,
            "Bob":65,
            "Carol":82,
            "David":59
            }


#Accessing values by key
print(students["Alice"])

#get accesses safely
print(students.get("Carol"))

#keys returns all keys
print(students.keys())

#values returns all values
print(students.values())

#items
print(students.items())

#update is used to add or change an item in the dictionary
students = {"Alice":78, "Bob":65, "Carol":82, "David":59}
students = {"Alice":90,
            "Bob":60 }
students.update({"Alice":90,"Bob":60})
print(students)








