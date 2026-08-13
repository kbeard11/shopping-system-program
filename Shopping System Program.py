#!/usr/bin/env python
# coding: utf-8

# In[ ]:


product_list = ['Salad Server Set', 'Party Serviette Holder', 'Tea Set', 'Mixing Bowl Set', 'Knife Block Set','Coffee Capsule Holder',
                'Plastic Sensor Soap Pump', 'Storage Bucket', 'Oven Glove', 'Apron','Biscuit Barrel', 'Chopping Board', 'Carioca Cups',
                'Soup Bowls', 'Elevate Wood Turner','Pasta Machine', 'Teapot', 'Cake Pop Scoop', 'Cookbook Stand', 'Chocolate Station',
                'Coffee Maker','Pepper Mill', 'Salt Mill', 'Glass Storage Jar', 'Measuring jug', 'Kitchen Scale', 'Tenderiser','Pizza Docker',
                'Knife Sharpener', 'Steel Cork Opener', 'Steel Garlic Press', 'Steel Can Opener','Stainless Steel Crank Flour Sifter',
                'Mineral Stone Mortar and Pestle', 'Citrus Cather','Cherry & Olive Pitter', 'Multi Grater-Detachable', 
                'Stainless Steel Colander', 'Steel Pizza Pan','Pop Container']

price_list = [18.70, 11.95, 39.95, 49.95, 99.95, 29.95, 79.95, 24.95, 9.95, 29.95, 39.95, 12.95, 54.95, 43.00, 19.95,144.95, 29.95, 
              9.95, 29.95, 34.95, 29.00, 84.94, 84.95, 4.95, 19.95, 39.95, 34.95, 19.95, 79.95, 36.95,34.95, 36.95, 33.95, 74.95,
               19.95, 27.95, 26.95, 44.95, 12.95, 22.95]


product_code = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27,28, 29, 30, 31, 
                32, 33, 34, 35, 36, 37, 38, 39]

shopping_record_list = []  

def show_catalogue():
    """
    Display the full product catalogue in a two-column table.

    Retrieves product codes, names, and prices from global lists and prints
    them in a formatted layout for the user.
    """
    print("Catalogue\n")
    print("{:<4}\t{:<35}\t{:<8}\t{:<4}\t{:<35}\t{:<8}".format("Code", "Product", "Price $", "Code", "Product", "Price $"))
    print("{:<4}\t{:<35}\t{:<8}\t{:<4}\t{:<35}\t{:<8}".format("-" * 4, "-" * 35, "-" * 8, "-" * 4, "-" * 35, "-" * 8))

    for i in range(0, 40, 2):
        left_code = product_code[i]
        left_product = product_list[i]
        left_price = price_list[i]

        right_code = product_code[i + 1]
        right_product = product_list[i + 1]
        right_price = price_list[i + 1]
        print("{:<4}\t{:<35}\t{:<8.2f}\t{:<4}\t{:<35}\t{:<8.2f}".format(left_code, left_product, left_price,right_code, right_product, 
                                                                        right_price))
def int_check(x):
    """
    Check whether a string contains only numeric characters.

    Parameters
    ----------
    x : str
        The string to validate.

    Returns
    -------
    bool
        True if the string contains only digits, False otherwise.
    """
    for i in range(len(x)): 
        if x[i] in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            return False 
    return True

def is_valid_code(product_code):
    """
    Validate a product code entered by the user.

    Ensures the input is numeric and within the valid range (0–39).

    Parameters
    ----------
    product_code : str
        The raw input string representing the product code.

    Returns
    -------
    bool
        True if the code is valid, False otherwise.
    """
    if product_code == "" or product_code[0] == '-' or product_code == " ": 
        print('Invalid code')
        return False
    elif int_check(product_code.upper()) == False: 
        print('Invalid code. Code must be a number')
        return False
    elif int(product_code.isdigit()) <= 0: 
        print('Invalid code. Code is a number from 0 to 39')
        return False
    elif int(product_code) < 0 or int(product_code) > 39: 
        print('Invalid code. Code is a number from 0 to 39')
        return False
    else:
        return True

def is_valid_quantity(quantity):
    """
    Validate a quantity entered by the user.

    Ensures the input is numeric and within the valid range (1–29).

    Parameters
    ----------
    quantity : str
        The raw input string representing the quantity.

    Returns
    -------
    bool
        True if the quantity is valid, False otherwise.
    """
    if quantity[0] == '-' or quantity == '': 
        print('Invalid quantity')
        return False
    elif int_check(quantity.upper()) == False: 
        print('Invalid quantity. Quantity must be a number')
        return False
    elif quantity.isdigit() <= 0: 
        print('Invalid quantity. Quantity must be a number from 1 to 29')
        return False
    elif int(quantity) <= 0 or int(quantity) >= 30: 
        print('Invalid quantity. Quantity must be a number from 1 to 29')
        return False
    else:
        return True

def total_cost():
    """
    Calculate and display the total cost of all shopping records.

    Iterates through shopping_record_list, extracts the cost field from each
    record, sums the values, and prints the final total.
    """
    total = 0.00 

    for record in shopping_record_list:
        parts = record.split(";") 
        for i in range(len(parts)):
            parts[i] = parts [i].strip() 

        cost =  float(parts[7])
        total += cost 

    total = round(total, 2) 
    print(f'Total Cost: ${total}') 

def show_records():
    """
    Display all shopping records in a formatted table.

    Each record includes membership status, product details, quantity,
    shipping method, shipping fee, and total cost. If no records exist,
    a message is displayed instead.
    """
    if len(shopping_record_list) == 0:  
        print("No records found")
        return

    print("\n{:<10}\t{:<4}\t{:<35}\t{:<7}\t{:<8}\t{:<15}\t{:<14}\t{}".format("Membership", "Code", "Product", "Price $","Quantity", 
                                                                             "Shipping Method","Shipping Fee $", "Cost $"))
    print("\n{:<10}\t{:<4}\t{:<35}\t{:<7}\t{:<8}\t{:<15}\t{:<14}\t{}".format("-" * 10, "-" * 4, "-" * 35, "-" * 7,"-" * 8, "-" * 15, "-" * 14, 
                                                                             "-" * 6))

    for record in shopping_record_list:
        parts = record.split(";") 
        for i in range(len(parts)):
            parts[i] = parts[i].strip()
        print("{:<10}\t{:<4}\t{:<35}\t{:<7}\t{:<8}\t{:<15}\t{:<14}\t{}".format(parts[0], parts[1], parts[2], parts[3],parts[4], parts[5], 
                                                                               parts[6], parts[7]))
    print('\n')
    total_cost()

def sort_records():
    """
    Sort and merge shopping records by product code.

    Records are parsed into structured lists, sorted by code, and merged
    when duplicate product codes appear. Quantities and costs are combined
    for duplicates. The final sorted table is printed.
    """
    if len(shopping_record_list) == 0: 
        print("No records found")
        return

    parsed = [] 

    for record in shopping_record_list:
        parts = record.split(";")  
        for i in range(len(parts)):
            parts[i] = parts[i].strip()
        code = int(parts[1])
        product = str(parts[2])
        price = float(parts[3])
        quantity = int(parts[4])
        cost = float(parts[7])
        parsed.append([code, product, price, quantity, cost])

    parsed.sort()  
    merged = []  

    for item in parsed:
        if len(merged) == 0:
            merged.append(item)
        else:
            last = merged[-1]  
            if last[0] == item[0]: 
                last[3] += item[3]  
                last[4] += item[4]  
            else:
                merged.append(item)

    print("{:<4}\t{:<35}\t{:<7}\t{:<8}\t{}".format("Code", "Product", "Price $", "Quantity", "Cost $"))
    print("{:<4}\t{:<35}\t{:<7}\t{:<8}\t{}".format("-" * 4, "-" * 35, "-" * 7, "-" * 8, "-" * 6))

    for item in merged:
        code = item[0]
        product = item[1]
        price = item[2]
        quantity = item[3]
        cost = item[4]

        print("{:<4}\t{:<35}\t{:<7.2f}\t{:<8}\t{:<.2f}".format(item[0],item[1],item[2],item[3],item[4]))

def add_record():
    """
    Collect a shopping record from user input.

    Prompts the user for membership status, product code, quantity, and
    shipping method. Validates each input, calculates shipping fees and
    final cost, and stores the completed record in shopping_record_list.

    Entering 'End' displays all records and exits the input loop.
    """
    flag = True 
    while flag == True: 

        prompt = 'Membership status ("Yes", "No", or "End"): ' 
        membership = input(prompt).strip()

        # Case insensitive membership status check
        if membership.casefold() == "end": 
            show_records()
            flag = False
            continue

        while membership.casefold() not in ['yes','no']: 
            print("Invalid membership status. Please enter Yes, No, or End.")
            membership = input(prompt).strip() 

        prompt = 'Product code: '
        product_code = input(prompt).strip()

        while not is_valid_code(product_code): 
            product_code = input(prompt).strip() 

        product_name = product_list[int(product_code)] 
        unit_price = price_list[int(product_code)] 

        prompt = 'Quantity: '
        quantity = input(prompt).strip()

        while not is_valid_quantity(quantity): 
            quantity = input(prompt).strip() 

        prompt = 'Shipping method ("Delivery" or "Pick-up"): '
        shipping_method = input(prompt).strip()

        while shipping_method not in ['Delivery','Pick-up']: 
            print('Invalid shipping method. Enter "Delivery" or "Pick-up"')
            shipping_method = input(prompt).strip() 

        if shipping_method == "Pick-up":
            shipping_fee = 0
        else:
            shipping_fee = 2 + (int(quantity) - 1) * 1.6

        subtotal = unit_price * int(quantity) + shipping_fee

        if membership.casefold() == "yes":
            cost = subtotal * 0.9
        else:
            cost = subtotal

        cost = round(cost, 2)
        shipping_fee = round(shipping_fee, 2)

        record = membership + "; " + str(product_code) + "; " + product_name + "; " + str(unit_price) + "; " + str(quantity) + "; " + shipping_method + "; " + str(shipping_fee) + "; " + str(cost)

        shopping_record_list.append(record)

def main():
    """
    Run the main menu loop for the shopping cart system.

    Displays menu options and routes the user to catalogue display,
    record entry, record viewing, sorting, or exiting the program.
    """ 
    while True:
        print('\n',"----Shopping Menu----\n")
        print("1. Show Catalogue")
        print("2. Add Record")
        print("3. Show Records")
        print("4. Sort Records")
        print("5. Exit Menu",'\n')

        option = input("Enter 1-5: ")

        if option == "1":
            show_catalogue()

        elif option == "2": 
            print('\n')
            add_record()

        elif option == "3":
            show_records()

        elif option == "4":
            sort_records()

        elif option == "5":
            print("Exiting Menu")
            break
        else:
            print("Error: Input must be an option between 1 and 5")

if __name__ == "__main__":
    main()


# In[ ]:




