name = "penguin"
age = 15
is_student = True
weight = 38.5
print("Name is:", name)
print("Data of name type is: ", type(name))
print("Name is:", age)
print("Data of age type is: ", type(age))
print("Name is:", is_student)
print("Data of is_student type is: ", type(is_student))
print("Name is:", weight)
print("Data of weight type is: ", type(weight))
print("\nAfter type casting...")
age = str(age)
print(age)
print("Data type of age is: ", type(age))
weight = int(weight)
print(weight)
print("Data type of weight is: ", type(weight))