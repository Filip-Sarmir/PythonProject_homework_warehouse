Balance = 100

warehouse = {
    "banana": {"product_quantity" : 300, "product_price" : 2 },
    "apple":  {"product_quantity" : 300, "product_price": 3 },
    "orange": {"product_quantity" : 300, "product_price": 4 }
}

history = []

        ###types of commands: balance, sale, purchase, account, list, warehouse, review, end

while True:
    print("Available commands: balance, sale, purchase, account, list, warehouse, review, end")
    command = input("Enter a command: ")
    if command == "end":
        break
    elif command == "balance":
        amount = int(input("Enter amount to add or subtract: "))
        Balance = Balance + amount
        history.append("BALANCE")
        print("Current balance:", Balance)
    elif command == "sale":
        product_name = input("Enter product name")
        product_quantity = int(input("Enter product quantity: "))

        if product_name not in warehouse:
            print("Product not found.")
        elif warehouse[product_name]["product_quantity"] < product_quantity:
            print("Not enough items in warehouse.")
        else:
            warehouse[product_name]["product_quantity"] -= product_quantity
            Balance +=warehouse [product_name]["product_price"] * product_quantity
            history.append("SALE")
            print("Sale completed. Current balance:", Balance)
    elif command == "purchase":
        product_name = input("Enter product name")
        product_quantity = int(input("Enter product quantity: "))
        if product_name not in warehouse:
            print("Product not found.")
        else:
            total_price = warehouse[product_name]["product_price"] * product_quantity
            if Balance < total_price:
                print("Not enough money in account.")
            else:
                warehouse[product_name]["product_quantity"] += product_quantity
                Balance -= total_price
                history.append("PURCHASE")
                print("Purchase completed. Current balance:", Balance)
    elif command == "account":
        print("Current balance:", Balance)
    elif command == "list":
        for product_name in warehouse:
             print(product_name,
                    "Quantity:",warehouse[product_name]["product_quantity"],
                    "Price:",warehouse[product_name]["product_price"])
        print("List command selected")
    elif command == "warehouse":
        product_name = input("Enter product name")
        if product_name not in warehouse:
            print("Product not found.")
        else:
            print("Product_info:", warehouse[product_name]["product_quantity"], warehouse[product_name]["product_price"])

    elif command == "review":
        for item in history:
            print(item)
    else:
        print("Invalid command")


