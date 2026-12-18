kurslar = {
    "Python": {"Toxir", "Sobir", "Bakir", "Jalil"},
    "Java": {"Sobir", "Jalil", "Anvar"},
    "Frontend": {"Toxir", "Bakir", "Anvar"}
}
#----------------------------------------------------------------
barcha_oquvchilar = set()
for oquvchilar in kurslar.values():
    barcha_oquvchilar.update(oquvchilar)
print("\n1. Barcha o'quvchilar:", barcha_oquvchilar)

#---------------------------------------------------------------------------
umumiy_python_java = kurslar["Python"].intersection(kurslar["Java"])
print("2. Python ∩ Java:", umumiy_python_java)

# ---------------------------------------------------------------------------
faqat_python = kurslar["Python"].difference(kurslar["Java"], kurslar["Frontend"])
print("3. Faqat Python:", faqat_python)

# ------------------------------------------------------------------------------
ikkala_kursda = kurslar["Java"].intersection(kurslar["Frontend"])
print("4. Java ∩ Frontend:", ikkala_kursda)

# ------------------------------------------------------------------------------
print("5. Kurslar bo'yicha o'quvchilar soni:")
for kurs, oquvchilar in kurslar.items():
    print(f"   {kurs}: {len(oquvchilar)} ta o'quvchi")