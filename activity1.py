print("=== Grocery Billing Queue ===\n")

low_price_items = 0
medium_price_items = 0
high_price_items = 0
customers_served = 0
total_sales = 0
billing = True

while billing:
    customer_name = input("Customer name: ")
    item_count = int(input("Number of items: "))

    if item_count <= 0:
        print("Invalid item count.\n")
        continue

    customer_total = 0
    item_number = 1

    while item_number <= item_count:
        item_name = input("Item name: ")
        price = int(input("Price: "))
        quantity = int(input("Quantity: "))

        if price <= 0 or quantity <= 0:
            print("Invalid price or quantity.")
            continue

        item_total = price * quantity
        print(item_name, ":", quantity, "x", price, "=", item_total)
        customer_total += item_total

        if price < 50:
            low_price_items += quantity
        elif price <= 100:
            medium_price_items += quantity
        else:
            high_price_items += quantity

        item_number += 1

    customers_served += 1
    total_sales += customer_total
    print("Total for", customer_name, ":", customer_total, "\n")

    next_customer = input("Next customer? (yes/no): ")
    if next_customer != "yes":
        billing = False

print("\n=== Report ===")
for band_name, count in [("Low", low_price_items), ("Medium", medium_price_items), ("High", high_price_items)]:
    print(band_name, ": ", end="")
    for i in range(count):
        print("*", end="")
    print()

print("Customers served:", customers_served)
print("Total sales:", total_sales)
