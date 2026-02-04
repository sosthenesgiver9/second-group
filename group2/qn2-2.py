countries = ("Tanzania", "Kenya", "Uganda", "Rwanda", "Burundi")

#indexing is a way of accessing individual elements using an index
print(countries[0])
print(countries[4])
print(countries[-2])

#slicing is used to extract a part of a sequence
print(countries[0:3])
print(countries[::2])
print(countries[::-2])
print(countries[1:2])

#count is used to show how many times the element has appeared
print(countries.count("Tanzania"))

#index is used to show position of an element
print(countries.index("Burundi"))

