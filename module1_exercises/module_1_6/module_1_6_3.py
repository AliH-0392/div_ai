def process_order(customer_name, *items, **details):

    print(f"Customer: {customer_name}")

    if not items:
        return 0
    else:
        print(f"Orders: {list(items)}")
    
    for k, v in details.items():

        print(f"{k}: {v}")


process_order("Bob", "Pizza", "Coke", delivery_time="6 PM", address="123 Main St")