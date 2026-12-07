words = ["python", "is", "very", "powerful", "and", "easy", "to", "learn"]


"""words siyahısından uzunluğu 3-dən böyük olan sözlər üçün {söz: uzunluq} dictionary-si yaradın.
Gözlənilən: {'python': 6, 'very': 4, 'powerful': 8, 'easy': 4, 'learn': 5}"""

long_words = {}

for word in words:
    if len(word) > 3:
        long_words[word] = len(word)

print(long_words)