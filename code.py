import pandas as pd
import mysql.connector as sqltor
print("WELCOME TO JAYA SHOP")
print("--------------------------------------------------------------------------------")
print("YOU MAY VISIT OUR SHOP")
print("SHOP NO.10, LUHAR FALIA, FISH MARKET, NEAR TIN BATTI, NANI DAMAN")
print("NANI DAMAN- 396210")
print()
# Connect to MySQL database
mycon = sqltor.connect(host="localhost", user="root", passwd="0128", database="niyati")
if mycon.is_connected():
    print("Connected to the database.")
else:
    print("Error connecting to the database.")
print("""
            SELECT THE CATEGORY
            1) KITCHEN WARE
            2) HOUSE WARE
            3) HOUSE CLEANING & BATHROOM CLEANING
    """)

category = int(input("Please select a category (1-3): "))
table_name = ""
if category == 1:
    print("You selected: KITCHEN WARE")
    table_name = "ITEMS"
elif category == 2:
    print("You selected: HOUSE WARE")
    table_name = "ITEMS2"
elif category == 3:
    print("You selected: HOUSE CLEANING & BATHROOM CLEANING")
    table_name = "ITEMS3"
else:
    print("Invalid category.")
    mycon.close()
    exit()

# Fetch items from the selected category table
query = f"SELECT SR_NO, PRODUCT_NAME, MRP FROM {table_name};"
items_df = pd.read_sql(query, mycon)
print("Available items:")
print(items_df)

# Item Selection and Billing
print("\nSELECT ITEMS BY ENTERING THE ITEM ID")
items = []  # List to store selected items (name and price)
total_price = 0

num_items = int(input("How many products do you want to purchase?: "))
for _ in range(num_items):
    item_id = int(input("Enter Item ID to add: "))
    item = items_df[items_df['SR_NO'] == item_id]
 if not item.empty:
        item_name = item.iloc[0]['PRODUCT_NAME']
        item_price = item.iloc[0]['MRP']
        items.append((item_name, item_price))
        total_price += item_price
    else:
        print("Invalid Item ID.")
more_items = input("Do you want to buy anything else? (y/n): ").lower()
if more_items == 'y':
    extra_items = int(input("How many more products do you want to add?: "))
    for _ in range(extra_items):
        item_id = int(input("Enter Item ID to add: "))
        item = items_df[items_df['SR_NO'] == item_id]
        if not item.empty:
            item_name = item.iloc[0]['PRODUCT_NAME']
            item_price = item.iloc[0]['MRP']
            items.append((item_name, item_price))
            total_price += item_price
        else:
            print("Invalid Item ID.")

payment = int(input("SELECT THE MODE OF PAYMENT (1 for CASH, 2 for UPI, 3 for CARD): "))
discount = 0

if payment == 1:  # CASH
    discount = 0.05 * total_price  # 5% discount for CASH
elif payment == 2:  # UPI
    discount = 0.10 * total_price  # 10% discount for UPI
elif payment == 3:  # CARD
    discount = 0.07 * total_price  # 7% discount for CARD
else:
    print("Invalid payment mode selected. No discount applied.")
carry_bag = input("Do you need a carry bag? (Type 'y' for YES or 'n' for NO): ")
carry_bag_cost = 10 if carry_bag.lower() == 'y' else 0
GST = 0.18 * (total_price - discount)  # 18% GST on discounted total price
total_price_with_GST = (total_price - discount) + GST + carry_bag_cost
print("\n------------------------BILL------------------------")
name = input("Enter customer name: ")
no = input("Enter customer phone number: ")
address = input("Enter customer address (optional): ")

# If address is left blank, set it to "Not provided"
if not address:
    address = "Not provided"
print(f"Name of the customer: {name}")
print(f"Phone number: {no}")
print(f"Address: {address}")
# Displaying payment mode and applied discoount
if payment == 1:
    print("Mode of payment: CASH")
    print("You got a 5% discount.")
elif payment == 2:
    print("Mode of payment: UPI")
    print("You got a 10% discount.")
elif payment == 3:
    print("Mode of payment: CARD")
    print("You got a 7% discount.")

print(f"Discount applied: Rs. {discount:.2f}")
# Displaying purchased items
print("\nItems purchased:")
for item in items:
    print(f"Item: {item[0]}, Price: Rs. {item[1]:.2f}")

print(f"\nTotal price without GST and discount: Rs. {total_price:.2f}")
print(f"Total discount: Rs. {discount:.2f}")
print(f"GST (18%): Rs. {GST:.2f}")
print(f"Carry Bag cost: Rs. {carry_bag_cost}")
print(f"Total price with GST: Rs. {total_price_with_GST:.2f}")
# Exit or continue
user_input = input("\nPress Enter to make another entry or type 'exit' to finish: ")
if user_input.lower() == "exit":
    print("Thank you for shopping with us!")
else:
    print("You may continue shopping.")
# Close the database connection
mycon.close()
