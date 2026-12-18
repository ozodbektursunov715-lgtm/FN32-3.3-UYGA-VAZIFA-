students = {
    "Toxir": [5, 4, 3, 4, 4],
    "Sobir": [4, 5, 5, 4, 3],
    "Bakir": [3, 3, 4, 5, 5],
    "Jalil": [5, 5, 4, 5, 5]
}
new_students={}
for key ,baho in students.items():
    y=0
    for grade in baho:
        y+=grade
    new_students[key]=y
print(new_students)    
        