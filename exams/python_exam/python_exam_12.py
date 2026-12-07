cars = {
    "BMW": {"price": 45000, "year": 2020},
    "Mercedes": {"price": 60000, "year": 2022},
    "Toyota": {"price": 25000, "year": 2018},
    "Kia": {"price": 30000, "year": 2021},
    "Audi": {"price": 50000, "year": 2019},
    "Hyundai": {"price": 28000, "year": 2023}
}
#a)Qiyməti 30 000 AZN-dən aşağı olan avtomobilləri tapın.
#b)qiymətə görə avtomobilləri artan sıra ilə sıralayın.

for k, v in cars.items():

    if(v["price"] < 30000):
        print(k, v)


def masinQiymeti(ad):
    return cars[ad]["price"]

sortedCarsByPrice = {k: cars[k] for k in sorted(cars, key = masinQiymeti)}

#print(cars.values())
print(sortedCarsByPrice)



