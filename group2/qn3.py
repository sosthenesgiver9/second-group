languages = {"Python","Java","C++","JavaScript","Go"}

#add is used to
languages.add("Html")
print(languages)

#remove emits a specified element which exists in the list
languages.remove("C++")
print(languages)

#discard emits a specified element from the list and can be an element which does not exist
languages.discard("Go")
print(languages)

languages.discard("Java")
print(languages)

#union is combination of elements found in different sets
languages = {"Python","Java","C++","JavaScript","Go"}
technologies = {"Ai","Cloud Computing","Data Science"}
languages|technologies
print(languages|technologies)

#intersection shows the common element found in different sets
languages & technologies
print(languages & technologies)

#difference shows elements found in a specific set
languages - technologies
print(languages - technologies)

technologies - languages
print(technologies - languages)
