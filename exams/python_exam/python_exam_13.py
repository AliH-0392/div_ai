"""
calculate(a, op, b) funksiyası yazın. op yalnız '+', '-', '*', '/' ola bilər.
    1. Əməliyyatın nəticəsini qaytarsın.
    2. Sıfıra bölmədə (ZeroDivisionError) 'Sıfıra bölmək olmaz' mətnini qaytarsın.
    3. Ədəd və string qarışığında (TypeError) 'Yalnız ədəd daxil edin' mətnini qaytarsın.
    4. op yuxarıdakı dörddən biri deyilsə, ValueError('Naməlum əməliyyat: ...') qaldırsın (funksiya daxilində tutulmasın).
"""

def calculate(a, op, b):

   # op = ["+", "-", "*", "/"]
   try:
        match op:
            case "+":
                return a + b
            case "-":
                return a - b
            case "*":
                return a * b
            case "/":
                if(b == 0):
                    return "0-a bolmek olmaz"
                return a / b
            case _:
                raise ValueError(f"ancaq bu emeliyyatlar:\n {op}")

   except ZeroDivisionError:
        return "Sifira bolme olmaz"
   except TypeError:
        return "Yalniz eded"

        # excepti duzelt


   
        


print(calculate(3, "+", 6))
print(calculate(2, "/", 0))
print(calculate(1, "salam", 1))