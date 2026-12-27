Age = 37
Marks = 90.78

print(type(Age)) 
print(type(Marks))

print(id(Age))
print(id(Marks))

#In Python, type() is a built-in function used to identify the data type of an object.
#6. Is id() the actual RAM address?
#This is an important technical point:
# Python guarantees that id() is unique among objects whose lifetimes overlap.
#In CPython, id() is typically based on the object's memory address.#
#Python does not guarantee that it is a physical RAM address in every implementation.