employee = {
    "name": "Niteesh",
    "age": 30,
    "city": "Bangalore",
    "role": "AI Engineer",
    "department": "AIEngineering"
}

print(employee)

print(employee["name"])
print(employee["age"])

employee["experience"] = 5 # adding a new key-value pair
print(employee)

employee["age"] = 31 # updating an existing key-value pair
print(employee)

employee.pop("city") # removing a key-value pair
print(employee)

print(employee.get("role")) # accessing a value using the get() method

print(employee.values()) # accessing all values in the dictionary

for key, value in employee.items():
    print(key, ":", value)
 
