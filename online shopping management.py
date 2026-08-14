class Product:
    def _init_(self, product_id, name, category, price, stock):
        self.product_id = product_id
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def display(self):
        print("==============================")
        print("Product ID:", self.product_id)
        print("Name:", self.name)
        print("Category:", self.category)
        print("Price:", self.price)
        print("Stock:", self.stock)

    def update_price(self, new_price):
        self.price = new_price
        print("Price updated successfully")

    def update_stock(self, quantity):
        self.stock += quantity
        print("Stock updated successfully")


products = []
cart = []


def add_product():
    print("\nAdd Product")

    product_id = int(input("Enter Product ID: "))
    name = input("Enter Product Name: ")
    category = input("Enter Category: ")
    price = float(input("Enter Price: "))
    stock = int(input("Enter Stock: "))

    product = Product(product_id, name, category, price, stock)
    products.append(product)

    print("Product added successfully")


def view_products():
    if len(products) == 0:
        print("No products found")
        return

    for product in products:
        product.display()


def search_product():
    product_id = int(input("Enter Product ID: "))

    for product in products:
        if product.product_id == product_id:
            product.display()
            return product

    print("Product not found")
    return None


def remove_product():
    product_id = int(input("Enter Product ID: "))

    for product in products:
        if product.product_id == product_id:
            products.remove(product)
            print("Product removed successfully")
            return

    print("Product not found")


def update_price():
    product = search_product()

    if product:
        new_price = float(input("Enter New Price: "))
        product.update_price(new_price)


def update_stock():
    product = search_product()

    if product:
        quantity = int(input("Enter Stock Quantity to Add: "))
        product.update_stock(quantity)


def add_to_cart():
    product = search_product()

    if product:
        quantity = int(input("Enter Quantity: "))

        if quantity <= product.stock:
            cart.append((product, quantity))
            product.stock -= quantity
            print("Product added to cart")
        else:
            print("Not enough stock")


def view_cart():
    if len(cart) == 0:
        print("Cart is empty")
        return

    total = 0

    print("\n========== YOUR CART ==========")

    for product, quantity in cart:
        amount = product.price * quantity

        print("Product:", product.name)
        print("Quantity:", quantity)
        print("Price:", product.price)
        print("Amount:", amount)

        total += amount

    print("Total Amount:", total)


def place_order():
    if len(cart) == 0:
        print("Cart is empty")
        return

    total = 0

    for product, quantity in cart:
        total += product.price * quantity

    print("\n========== ORDER ==========")
    print("Order placed successfully")
    print("Total Amount:", total)

    cart.clear()


while True:
    print("\n================================")
    print("     ONLINE SHOPPING SYSTEM")
    print("================================")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Remove Product")
    print("5. Update Price")
    print("6. Update Stock")
    print("7. Add To Cart")
    print("8. View Cart")
    print("9. Place Order")
    print("10. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        add_product()

    elif choice == 2:
        view_products()

    elif choice == 3:
        search_product()

    elif choice == 4:
        remove_product()

    elif choice == 5:
        update_price()

    elif choice == 6:
        update_stock()

    elif choice == 7:
        add_to_cart()

    elif choice == 8:
        view_cart()

    elif choice == 9:
        place_order()

    elif choice == 10:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice")