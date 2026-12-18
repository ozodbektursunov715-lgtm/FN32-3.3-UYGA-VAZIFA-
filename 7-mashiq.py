products = {
    "olma": 12000,
    "banan": 25000,
    "uzum": 18000,
    "anor": 22000,
    "nok": 15000
}
set_nom = set(products.keys())
print("Maxsulot nomlari: ",set_nom)
#---------------------------------------------------------------------
set_narx = set(products.values())
print("Maxsulot narxlari: ",set_narx)
#---------------------------------------------------------------------
for nom,narx in products.items():
    print(f"{nom}:{narx}")
#---------------------------------------------------------------------
products["behi"]=27000
print("Yangi maxsulotdan keyin\n",products)

