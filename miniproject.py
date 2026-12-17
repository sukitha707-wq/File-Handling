class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self):
        return self.price * self.quantity


class Bill:
    def calculate(self, product):
        amount = product.total()
        tax = amount * 0.05
        total = amount + tax

        print("----- BILL -----")
        print("Product:", product.name)
        print("Price:", product.price)
        print("Quantity:", product.quantity)
        print("Amount:", amount)
        print("Tax (5%):", tax)
        print("Total Bill:", total)


p = Product("Pen", 10, 5)

b = Bill()
b.calculate(p)