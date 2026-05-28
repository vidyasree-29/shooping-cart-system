from abc import ABC, abstractmethod
# Encapsulation
class Account:
    def __init__(self, name, pwd):
        self.name = name
        self.__pwd = pwd

    def login(self):
        return input("Name: ") == self.name and input("Password: ") == self.__pwd
# Abstraction
class Payment(ABC):
    @abstractmethod
    def pay(self): pass
# Inheritance + Polymorphism
class UPI(Payment):
    def pay(self): print("Paid via UPI 🚗")

class Card(Payment):
    def pay(self): print("Paid via Card 🚗")
user = Account("Ram", "123")

if user.login():
    cabs = {"Mini":10, "Sedan":15}
    
    print("Cabs:", cabs)
    cab = input("Choose cab: ")
    km = int(input("Distance: "))

    total = cabs.get(cab, 0) * km
    print("Total Fare:", total)

    choice = input("1 UPI  2 Card: ")

    p = UPI() if choice == "1" else Card()
    p.pay()
else:
    print("Login Failed")