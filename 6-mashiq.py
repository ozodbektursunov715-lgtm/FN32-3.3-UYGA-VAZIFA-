students = {
    "Toxir": {"Python", "C++", "English"},
    "Sobir": {"Python", "Java"},
    "Bakir": {"C++", "English", "Python"},
    "Jalil": {"Java", "English"}
}
new_students={}
for key,qiziqish in students.items():
    s=0
    for grade in qiziqish:
        s+=1
    new_students[key]=s
print("Har bir nechta fan o'rganayotgani: ",new_students)
#--------------------------------------------------------------
set=set().union(*students.values())
print("Hammasini o'rganayotgan fanlari: ",set)
#--------------------------------------------------------------
umumiy=students["Toxir"].intersection(students["Bakir"])
print("Toxir va Bakirning umumiy fanlari: ",umumiy)
#---------------------------------------------------------------
for ism,fan in students.items():
    if ism=="Sobir":
        print("Faqatgina Sobir o'rganayotgan fanlar: ",fan)


    
   