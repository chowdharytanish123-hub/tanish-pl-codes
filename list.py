# Create a list of movies and do operations on it.
Movies = ["My demon", "All of us dead", "Business proposal", "Hidden", "Idol"]
print("Initial list :", Movies)
# Add a new movie at third position
Movies.insert(2, "Spring fever")
print("After inserting new movie at 3rd position :", Movies)
# Add a new movie at end of list
Movies.append("Gen z")
print("After adding at the end:", Movies)
# Remove one movie
Movies.remove("All of us dead")
print("After removing a movie:", Movies)
# Sort the list in alphabetical order and reverse it
Movies.sort()
Movies.reverse()
print("After sorting and reversing :", Movies)
# Modify the movie title at thr 4th position
Movies[3] = "Alive"
print("After modifying 4th position :", Movies)