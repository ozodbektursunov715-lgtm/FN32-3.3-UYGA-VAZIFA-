students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading", "coding"],
    "Bakir": ["swimming", "writing", "coding"],
    "Jalil": ["coding", "football", "reading"]
}
ts=set(students["Toxir"]).intersection(students["Sobir"])
tb=set(students["Toxir"]).intersection(students["Bakir"])
sj=set(students["Sobir"]).intersection(students["Jalil"])
#---------------------------------------------------------------
print("Toxir va Sobirning umumiy mashg'ulotlari:",ts)
print("Toxir va Bakirning umumiy mashg'ulotlari:",tb)
print("Sobirning va Jalil umumiy mashg'ulotlari:",sj)
