def calculate_average(*args):
    if not args:
        return 0
    return sum(args) / len(args)

print(calculate_average(1, 2, 3, 4, 5))