def print_profile(**kwargs):

    for k,v in kwargs.items():

        print(f"{k}: {v}")

print_profile(name="Alex", age=28, city="New York")