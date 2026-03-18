# Create two sets and do operations on it
Set1 = {1, 2, 3, 4}
Set2 = {3, 4, 5, 6}
# Union of set
print("Union of sets", Set1 | Set2)
# Intersection of set
print("Intersection of sets", Set1 & Set2)
# Difference of set
print("Difference between set1 & set2", Set1 - Set2)
# Add new element in set1
Set1.add(11)
print("After adding new element in set1", Set1)
# Remove element from set2
Set2.remove(5)
print("After removing element from set2", Set2)