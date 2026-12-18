students = {
    "Toxir": {
        "phone": "991234567",
        "city": "Fergana"
    },
    "Sobir": {
        "phone": "901234567",
        "city": "Tashkent"
    },
    "Bakir": {
        "phone": "991234567",
        "city": "Fergana"
    },
    "Jalil": {
        "phone": "931234567",
        "city": "Andijan"
    }
}
for ism,malumot in students.items():
    print(f"Ismi :{ism},\ntelfon nomeri:{malumot["phone"]},\nYashash manzili :{malumot["city"]}")
#-------------------------------------------------------------------------------
shaharlar = set()
for malumot in students.values():
    shaharlar.add(malumot['city'])

print("Qaytarilmasdan sharharlarni olindi: ",shaharlar)
#-------------------------------------------------------------------------------
tel = set()
for malumot in students.values():
    tel.add(malumot["phone"])

print("Qaytarilmasdan tel nomer olindi: ",tel)