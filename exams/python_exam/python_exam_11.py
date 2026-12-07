students = {
    "Ali":   {"grades": [70, 80, 90], "age": 19},
    "Aysel": {"grades": [95, 85, 90], "age": 21},
    "Leyla": {"grades": [50, 60, 55], "age": 20},
    "Elvin": {"grades": [75, 65, 70], "age": 18},
    "Nigar": {"grades": [88, 92, 84], "age": 22},
}
#Hər tələbənin ortalamasını {ad: ortalama} dictionary-si kimi tapın.

#students["ortalama"] = sum(students[""]["grades"]) / len(students[""]["grades"])

for k, v in students.items():

    students[k]["ortalama"] = int(sum(students[k]["grades"])) / int((len(students[k]["grades"])))

print(students)
