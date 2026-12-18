students = {
    "Toxir": ["991234567", "951112233"],
    "Sobir": ["991234567", "901234567"],
    "Bakir": ["951112233", "931112233"]
}
set=set().union(*students.values())
print("Tel raqamlar: ",set)