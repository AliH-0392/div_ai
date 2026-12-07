"""
 second_largest(*nums) funksiyası yazın: unikal ədədlər arasında ikinci ən böyüyü qaytarsın.
 Unikal ədəd 2-dən azdırsa None qaytarsın. Misal: second_largest(5, 9, 9, 3) nəticəsi 5.
"""

def second_largest(*nums):

    set_nums = set(nums)

    sorted_set = sorted(set_nums, reverse=True)

    return sorted_set

print(second_largest(5, 9, 9, 3)[1])