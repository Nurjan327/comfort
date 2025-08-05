class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def get_brand(self):
        return self.brand

    def set_brand(self, new_brand):
        self.brand = new_brand

my_car = Car("Toyota", 2015)

print("Марка машины:", my_car.get_brand())


my_car.set_brand("BMW")
print("Новая марка машины:", my_car.get_brand())



