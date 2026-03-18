# Create tuple of representing a hierarchy of courses
Courses =  (("Math", ("Algebra", "Geometry")), ("Science",))
# Access and print main subject names
print("Main subjects :")
for course in Courses:
    print(course[0])
# Access and print subtopics under Math
print("\nSubtopics under Math :")
print(Courses[0][1])
# Concatenate another tuple to another more courses
New_courses = (("English", ("Grammer", "Literature")),)
Course = Courses + New_courses
print("\nUpdated courses :")
print(Course)