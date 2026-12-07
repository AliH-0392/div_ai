import random

generate = random.sample(range(1, 101), 10)

siyahi = [48, 61, 64, 99, 6, 16, 39, 18, 59, 28]

# Verilmiş siyahıdan yalnız cüt və 10-dan böyük ədədləri seçib yeni siyahı qaytaran kod yazın. filter + lambda

yeni_siyahi = list(filter(lambda x : x > 10 and x % 2 == 0, siyahi)
)
print(yeni_siyahi)