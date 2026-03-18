# Create a dictionary with Name, Age and City as element and perform opertions on it
Person = {"Name" : "Siddhi", "Age" : 19, "City" : "Pune"}
print(Person)
# Add new element
Person["Course"] = "CSE"
print(Person)
# Update an existing element
Person["Age"] = 20
print(Person)
# Remove an element
Person.pop("City")
print(Person)
# Merge two dictionaries
Extra = {"College" : "MIT ADT", "Year" : "First"}
Person.update(Extra)
print(Person)