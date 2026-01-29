def gu_caffe_menu():
    menu = [
        ["Espresso", 65.00], ["Double Espresso", 85.00], ["Cappuccino", 95.00],
        ["Cafe Latte", 100.00], ["Americano", 80.00], ["Mocha", 110.00],
        ["Flat White", 95.00], ["Hot Chocolate", 90.00], ["Turkish Coffee", 50.00],
        ["Iced Americano", 90.00], ["Iced Latte", 110.00], ["Cold Brew", 105.00],
        ["Caramel Frappe", 130.00], ["Berry Smoothie", 140.00], ["Still Water", 25.00],
        ["Butter Croissant", 85.00], ["Almond Croissant", 95.00], ["Chocolate Brownie", 90.00],
        ["Cheesecake Slice", 140.00], ["Tiramisu", 150.00], ["Bagel w/ Cream Cheese", 110.00],
        ["Avocado Toast", 220.00], ["Grilled Cheese", 180.00], ["Chicken Panini", 240.00],
        ["Caesar Salad", 210.00]
    ]

    order_list = []
#cart
    print("WELCOME TO GU CAFFE")

    while True:
        print("\n--- MENU ---")
        
        for i in range(len(menu)):
            print(str(i + 1) + ". " + menu[i][0] + " - " + str(menu[i][1]) + " EGP")
        
       
        choice = input("Type number (1-25) or 'exit': ")
        #interface
        if choice == 'exit':
            break  
        #the exit
       
        if choice.isdigit():
            index = int(choice) - 1  
            if 0 <= index < len(menu):  
                order_list.append(menu[index])  
                print("Added: " + menu[index][0])
            else:
                print("Invalid number. Try 1-25.")
        else:
            print("Please enter a number.")

    
    print("\nGU CAFFE RECEIPT")
    total_price = 0
    
    if order_list:
        for item in order_list:
            print(item[0] + " - " + str(item[1]) + " EGP")
            total_price += item[1]
    else:
        print("No items purchased.")
    
    print("TOTAL: " + str(total_price) + " EGP")
gu_caffe_menu()