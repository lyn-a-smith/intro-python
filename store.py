from catalog import catalog

# Global variable for cart
cart = []


#Home page and menue
def header(text):
    print("-------------------------------------------")
    print(text)
    print("-------------------------------------------")

def menu():
    print("Menu")
    print(" 1. View Catalog")
    print(" 2. Search Product")
    print(" 3. View Cart")
    print(" 4. Clear Cart")
    print(" 5. Add Product to Catalog")
    # Add more menu options as needed

    print(" Q. Quit")

# Catalog and cart functions

def print_catalog():
    header(" - Catalog - ")
    for product in catalog:
        print(f" | {product['id']} | {product['title'].ljust(15)} | ${product['price']:.2f} |")

    answer = input("Type ID to add to cart (or N to close): ")
    if answer.lower() == "n":
        return
    else:
        add_product_to_cart(answer)
    print("-----------------------------------------")

def add_product_to_cart(product_id):
    found = False
    for product in catalog:
        # Cast both to string to ensure a match whether product_id is an int or str
        if str(product['id']) == str(product_id):
            found = True
            cart.append(product)
            print(f"Product '{product['title']}' added to cart.")
            break  # Moved inside the 'if' block!
            
    if not found:
        print("Sorry, Product not found.")
    print("-----------------------------------------")


def search_product():
    text = input("Search Item: ").lower()
    found = False
    for product in catalog:
        if text in product['title'].lower():
            print(f" | {product['id']} | {product['title']} | ${product['price']:.2f} |")
            found = True
            choice = input("Do you want to add this product to cart? (Y/N): ")
            if choice.lower() == "y":
                add_product_to_cart(product['id'])
            break
    if not found:
        print("Sorry, no products found.")
    print("-----------------------------------------")


"""
1. Create a new function called view_cart():
2. Print the header() with the menu options.
3. check if cart is empty.
4. for loop that returns the product id, title, and price
5. Update the main program loop to call view_cart() when the user selects option 3.
"""


def view_cart():
    header(" - Your Cart - ")
    if not cart:
        print("Your cart is empty.")
    else:
        for product in cart:
            print(f" | {product['id']} | {product['title'].ljust(15)} | ${product['price']:.2f} |")
    print(f"Total: ${cart_total():.2f}")
    print("-----------------------------------------")


"""
1. Create a function called cart_total() that calculates the total price of all items in the cart.
2. Create variabale for the total =
3. for loop for every product in cart
4. total += product price
5. return total
6. add to view_cart() to print the total price of items in the cart.
"""
def cart_total():
    total = 0
    for product in cart:
        total += product['price']
    return total

"""
1. Clear your cart
2. create function called clear_cart()
3. print" you cart has been cleared"`
4. add to menu option 4 for clear cart
5. add to main program loop to call clear_cart() when user selects option 4
"""


def clear_cart():
    cart.clear()
    print("Your cart has been cleared.")




"""
## mini-challenge: add new products to the catalog
1. Create a function called add_product_to_catalog()
2. Prompt the user to enter the product id
3. validate that the product id is unique (not already in the catalog)
    * it must be a number and not already used by another product
    *if not valid, print error message and return to menu
    *keep prompting until a valid id is entered
4. Prompt the user to enter the product title
5. Prompt the user to enter the product price
6. validate that the price is a valid number (float)
    * if not valid, print error message and return to menu
    * keep prompting until a valid price is entered 
7. Create a new product dictionary with the id, title, and price
8. Append the new product to the catalog list
9. Display the new product added to the catalog
10. Add a new menu option for adding a product to the catalog
11. Update the main program loop to call add_product_to_catalog() when the user selects the option
bonus: 
1. check that the product not already in the catalog by title (case-insensitive)
2. if the product already exists, print error message and return to menu
3. prevent adding duplicate products to the catalog
"""

def add_product_to_catalog():
    while True:
        try:
            product_id = int(input("Enter product ID: "))
            if any(str(product['id']) == str(product_id) for product in catalog):
                print("Error: Product ID already exists. Please enter a unique ID.")
                continue
            break
        except ValueError:
            print("Error: Invalid input. Please enter a valid number for the product ID.")

    while True:
        product_title = input("Enter product title: ").strip()
        if any(product['title'].lower() == product_title.lower() for product in catalog):
            print("Error: Product title already exists. Please enter a unique title.")
            continue
        break

    while True:
        try:
            product_price = float(input("Enter product price: "))
            break
        except ValueError:
            print("Error: Invalid input. Please enter a valid number for the product price.")

    new_product = {
        "id": product_id,
        "title": product_title,
        "price": product_price
    }
    catalog.append(new_product)
    print(f"Product '{product_title}' added to catalog with ID {product_id} and price ${product_price:.2f}.")




# Main Pragram Loop
options = ""
while options != "q" and options != "Q":
    header("Welcome to store")
    menu()
    
    options = input("Please select an option: ")
    if options == "1":
        print_catalog()
        # Add code to view catalog
    elif options == "2":
        search_product()
        # Add code to search product
    elif options == "3":
        view_cart()
    elif options == "4":
        clear_cart()
    elif options == "5":
        add_product_to_catalog()
    elif options.lower() == "q":
        print("Exiting the program. Goodbye!")
    else:
        print("** Error: Invalid option. Please try again. **")
        print("-----------------------------------------")