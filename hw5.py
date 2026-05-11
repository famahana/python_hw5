from abc import ABC, abstractmethod
class Pizza(ABC):
    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def get_cost(self):
        pass
class BasePizza(Pizza):
        def get_description(self):
            return "testo"

        def get_cost(self):
            return 100
class PizzaDecorator(Pizza):
    def __init__(self, pizza):
        self._pizza = pizza

    def get_description(self):
        return self._pizza.get_description()

    def get_cost(self):
        return self._pizza.get_cost()
class Cheese(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", cheese"

    def get_cost(self):
        return self._pizza.get_cost() + 20
class Tomato(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", tomato"

    def get_cost(self):
        return self._pizza.get_cost() + 15
class Ham(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", ham"

    def get_cost(self):
        return self._pizza.get_cost() + 25
class Pineapple(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", pineapple"

    def get_cost(self):
        return self._pizza.get_cost() + 30
class Mushroom(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", mushroom"

    def get_cost(self):
        return self._pizza.get_cost() + 10
class Olives(PizzaDecorator):
    def get_description(self):
        return self._pizza.get_description() + ", olives"

    def get_cost(self):
        return self._pizza.get_cost() + 5
margarita = Cheese(Tomato(BasePizza()))
four_cheese = Cheese(Cheese(Cheese(Cheese(BasePizza()))))
carpricciosa = Ham(Pineapple(Mushroom(Olives(BasePizza()))))
hawaiian = Pineapple(Ham(Cheese(Tomato(BasePizza()))))
print(f"{margarita.get_description()} - Cost: {margarita.get_cost()}")
print(f"{four_cheese.get_description()} - Cost: {four_cheese.get_cost()}")
print(f"{carpricciosa.get_description()} - Cost: {carpricciosa.get_cost()}")
print(f"{hawaiian.get_description()} - Cost: {hawaiian.get_cost()}")


class Ship:
    def __init__(self,name,country,speed):
        self.name = name
        self.country = country
        self.speed = speed
    def info(self):
        print(f"Ship Name: {self.name}, Country: {self.country}, Speed: {self.speed} knots")
class Frigate(Ship):
    def __init__(self,name,country,speed,missiles):
        super().__init__(name,country,speed)
        self.missiles = missiles
    def info(self):
        super().info()
        print(f"Missiles: {self.missiles}")   
class Cruiser(Ship):
    def __init__(self,name,country,speed,aircraft):
        super().__init__(name,country,speed)
        self.aircraft = aircraft
    def info(self):
        super().info()
        print(f"Aircraft: {self.aircraft}")
class Destroyer(Ship):
    def __init__(self,name,country,speed,torpedoes):
        super().__init__(name,country,speed)
        self.torpedoes = torpedoes
    def info(self):
        super().info()
        print(f"Torpedoes: {self.torpedoes}")
class Port:
    def __init__(self):
        self.ships = []
    def add_ship(self,ship):
        self.ships.append(ship)
    def __iter__(self):
        return iter(self.ships)


frigate = Frigate("USS Freedom", "USA", 30, 16)
cruiser = Cruiser("HMS Queen Elizabeth", "UK", 25, 40)
destroyer = Destroyer("USS Decatur", "USA", 35, 8)
port = Port()
port.add_ship(frigate)
port.add_ship(cruiser)
port.add_ship(destroyer)
for ship in port:
    ship.info()