def stats(siyahi):

    ortalama = sum(siyahi) / len(siyahi)
    kicik = min(siyahi)
    boyuk = max(siyahi)

    
    return f"En boyuk: {boyuk}\nEn kicik: {kicik}\nOrtalma: {ortalama}"

siyahi = [15, 45, 30]
print(stats(siyahi))

print("\n")

def isPrime(n):

    if n <= 1:
        print(False)
    
    else:
        flag = True

        for i in range(2, int(n**0.5) + 1):
            
            if n % i == 0:
                flag = False
                break

    

    return flag

print(isPrime(5))
print(isPrime(12))
