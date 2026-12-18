students = {
    "Toxir": {
        "age": 17,
        "grades": [5, 4, 5, 3],
        "hobbies": ["coding", "football", "reading"]
    },
    "Sobir": {
        "age": 18,
        "grades": [4, 5, 4, 5],
        "hobbies": ["football", "swimming"]
    },
    "Bakir": {
        "age": 17,
        "grades": [3, 4, 5, 4],
        "hobbies": ["coding", "swimming", "reading"]
    }
}

print("\n1. Ism va yosh:")
for ism, malumot in students.items():
    print(f"   {ism}: {malumot['age']} yosh")

#------------------------------------------------------------
print("2. Baholar yig'indisi:")
for ism, malumot in students.items():
    print(f"   {ism}: {sum(malumot['grades'])}")

#------------------------------------------------------------
print("3. Mashg'ulotlar soni:")
for ism, malumot in students.items():
    print(f"   {ism}: {len(malumot['hobbies'])} ta")

#------------------------------------------------------------
barcha_hobbi = set()
for malumot in students.values():
    barcha_hobbi.update(malumot['hobbies'])
print("4. Barcha mashg'ulotlar:", barcha_hobbi)

#------------------------------------------------------------
umumiy_hobbi = set(students["Toxir"]["hobbies"]).intersection(
    set(students["Bakir"]["hobbies"])
)
print("5. Toxir va Bakir mashg'ulotlari:", umumiy_hobbi)

#------------------------------------------------------------
yoshlar = set()
for malumot in students.values():
    yoshlar.add(malumot['age'])
print("6. Yoshlar seti:", yoshlar)