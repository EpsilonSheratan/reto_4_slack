class MenuItem:
    def __init__(self, name: str, price: float):
        self.__name = name
        self.__price = price
    
    def get_name(self) -> str:
        return self.__name
    
    def set_name(self, name: str):
        self.__name = name
    
    def get_price(self) -> float:
        return self.__price
    
    def set_price(self, price: float):
        self.__price = price
    
    def total_price(self, quantity: int = 1) -> float:
        return self.__price * quantity


class Beverage(MenuItem):
    def __init__(self, name, price, mlsize: str):
        super().__init__(name, price)
        self.__mlsize = mlsize
    
    def get_mlsize(self) -> str:
        return self.__mlsize
    
    def set_mlsize(self, mlsize: str):
        self.__mlsize = mlsize


class Appetizer(MenuItem):
    def __init__(self, name, price, grportion: str):
        super().__init__(name, price)
        self.__grportion = grportion
    
    def get_grportion(self) -> str:
        return self.__grportion
    
    def set_grportion(self, grportion: str):
        self.__grportion = grportion


class MainCourse(MenuItem):
    def __init__(self, name, price, grportion: str):
        super().__init__(name, price)
        self.__grportion = grportion
    
    def get_grportion(self) -> str:
        return self.__grportion
    
    def set_grportion(self, grportion: str):
        self.__grportion = grportion


class Menu:
    def __init__(self):
        self.items = []

    def add_item(self, item: MenuItem):
        self.items.append(item)

    def show_menu(self):
        print("Menu del restaurante")
        for i, item in enumerate(self.items, start=1):
            print(f"{i}. {item.get_name()} - ${item.get_price():.2f}")


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item: MenuItem, quantity: int = 1):
        if quantity > 0:
            self.items.append((item, quantity))

    def total_order(self) -> float:
        return sum(item.total_price(quantity) for item, quantity in self.items)
    
    def total_with_discount(self) -> float:
        total = self.total_order()
        
        if len(self.items) >= 6:
            total *= 0.8
        elif len(self.items) >= 4:
            total *= 0.9
        
        has_main = any(isinstance(item, MainCourse) for item, _ in self.items)
        if has_main:
            discount_beverages = sum(
                item.total_price(quantity) * 0.5
                for item, quantity in self.items if isinstance(item, Beverage)
            )
            beverages_full = sum(
                item.total_price(quantity)
                for item, quantity in self.items if isinstance(item, Beverage)
            )
            total = total - beverages_full + discount_beverages
        
        return total
    
    def show_order(self):
        print("Orden actual: ")
        for item, quantity in self.items:
            print(f"{item.get_name()} x{quantity} - ${item.total_price(quantity):.2f}")
        print(f"Total sin descuento: ${self.total_order():.2f}")
        print(f"Total con descuento: ${self.total_with_discount():.2f}")

class Payment:
    def __init__(self):
        pass

    def pay(self, amount):
        raise NotImplementedError("Implementar pagar()")
    
class Card(Payment):
    def __init__(self, num, cvv):
        super().__init__()
        self.__num = num
        self.__cvv = cvv
        
    def get_num(self):
        return self.__num
    
    def set_num(self, num):
        self.__num = num
    
    def get_cvv(self):
        return self.__cvv
    
    def set_cvv(self, cvv):
        self.__cvv = cvv
    
    def pay(self, amount):
        print(f"Pagando ${amount:.2f} con tarjeta terminada en {self.__num[-4:]}")

class Cash(Payment):
    def __init__(self, amount_given):
        super().__init__()
        self.__amount_given = amount_given

    def get_amount_given(self):
        return self.__amount_given
    
    def set_amount_given(self, amount):
        self.__amount_given = amount

    def pay(self, amount):
        if self.__amount_given >= amount:
            print(f"Pago realizado en efectivo. Cambio: ${self.__amount_given - amount:.2f}")
        else:
            print(f"Fondos insuficientes. Faltan ${amount - self.__amount_given:.2f} para completar el pago.")

class Pay:
    def __init__(self, pay: Payment):
        self.__pay = pay

    def get_pay(self):
        return self.__pay
    
    def set_pay(self, pay: Payment):
        self.__pay = pay

    def process_pay(self, amount: float):
        print("Procesando pago...")
        self.__pay.pay(amount)

menu = Menu()
menu.add_item(Beverage("Coca Cola personal", 6000, "150ml"))
menu.add_item(Beverage("Lata de cerveza", 6000, "150ml"))
menu.add_item(Beverage("Jugo natural", 9500, "250ml"))
menu.add_item(Beverage("Soda", 11500, "250ml"))
menu.add_item(Appetizer("Sopa de pasta", 5000, "400gr"))
menu.add_item(Appetizer("Caldo de costilla", 4500, "400gr"))
menu.add_item(MainCourse("Crepe de pollo", 22500, "750gr"))
menu.add_item(MainCourse("Carne a la parrilla", 19000, "750gr"))
menu.add_item(MainCourse("Porcion de pizza", 7500, "200gr"))
menu.add_item(MainCourse("Hot dog", 10000, "400gr"))