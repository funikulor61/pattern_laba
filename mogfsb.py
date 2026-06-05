class Car:
    def __init__(self):
        self.engine = None
        self.color = None
        self.oil_type = None
        self.wheels = 0

    def __str__(self):
        return f"Автомобиль: {self.engine}, Вид топлива: {self.oil_type} , Цвет: {self.color}, Колеса: {self.wheels}"


class CarBuilder:
    def __init__(self):
        self.car = Car()

    def set_engine(self, engine: str):
        self.car.engine = engine
        return self
    
    def set_oil(self, oil: str):
        self.car.oil_type = oil
        return self

    def set_color(self, color: str):
        self.car.color = color
        return self

    def set_wheels(self, count: int):
        self.car.wheels = count
        return self

    def build(self):
        return self.car


# Использование:
my_car = (
    CarBuilder()
    .set_engine("V8 5.0L")
    .set_oil("Дрова")
    .set_color("Красный")
    .set_wheels(4)
    .build()
)

print(my_car)