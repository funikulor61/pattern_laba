from abc import ABC, abstractmethod

class MenuComponent(ABC):
    @abstractmethod
    def display(self, indent):
        pass

class Dish(MenuComponent):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self, indent):
        spaces = "    " * indent
        print(f"{spaces}- {self.name}: {self.price} руб.")

class ComboMeal(MenuComponent):
    def __init__(self, name):
        self.name = name
        self._items: list[MenuComponent] = []

    def add(self, item: MenuComponent):
        self._items.append(item)

    def display(self, indent: int = 0):
        spaces = "    " * indent
        print(f"{spaces}[Набор] {self.name}:")
        for item in self._items:
            item.display(indent + 1)


burger = Dish("Бургер", 350)
cola = Dish("Кола", 120)
ice_cream = Dish("Мороженое", 100)
bulba = Dish('Бульба', 228)
water = Dish('Водичка', 52)
grenki = Dish('Гренки', 101)
soup = Dish('Супчик', 160)
seledochka = Dish('Рыбка', 104)

lunch = ComboMeal("Музыкальный обед")
lunch.add(burger)
lunch.add(seledochka) 
lunch.add(bulba)
lunch.add(soup)

mega_combo = ComboMeal("Мега Ульра Супер Сногсшибательное Комбо")
mega_combo.add(lunch) 
mega_combo.add(ice_cream) 
mega_combo.add(grenki)
mega_combo.add(water)


print("Состав Мега Праздника:")
mega_combo.display()
