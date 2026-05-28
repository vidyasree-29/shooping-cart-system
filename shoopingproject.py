class Product:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    def get_price(self):
        return self.__price

    def display(self):
        print("Product:", self.name)
        print("Price:", self.__price)


class ShoppingCart(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price)
        self.quantity = quantity
        
    def total_cost(self):
        return self.get_price() * self.quantity
        
    def bill(self):
        total = self.total_cost()
        
        if total > 1000:
            print("Discount Applied!")
            total = total - (total * 0.10)
        else:
            print("No Discount")
        print("Total Bill:", total)
item = ShoppingCart("Shoes", 500, 3)
item.display()
item.bill()
