# random car learning practice 

class Car:
    def __init__(self):
        print("car init ")
        self.color = input("Enter car color = ")
        self.type = input("Enter type = ")
        self.mileage = float(input("Enter mileage = "))
        self.seat_capacity = int(input("Enter seat capacity = "))

    # def set_info(self):
        # self.color = input("Enter car color = ")
        # self.type = input("Enter type = ")
        # self.mileage = float(input("Enter mileage = "))
        # self.seat_capacity = int(input("Enter seat capacity = "))

    def base_info(self):
        print(f"color = {self.color}")
        print(f"type = {self.type}")
        print(f"mileage = {self.mileage}")
        print(f"seat_capacity = {self.seat_capacity}")


class Audi(Car):
    def __init__(self):
        super().__init__()  # this super will call init of the parent class and in multiple inheritance it call first parent init  like (anand , abhinav ) it call anand init
        print("audi Init ")
        self.electric = input("Enter electric = ")
        self.city = input("Enter city = ")
    # def set_audi_info(self):
    #     self.set_info()
    #     self.electric = input("Enter electric = ")
    #     self.city = input("Enter city = ")

    def audi_info(self):
        print(f"Electric = {self.electric}")
        print(f"City = {self.city}")

    def full_info(self):
        print("----------------")
        self.base_info()
        self.audi_info()




c1 = Audi()
# c1.set_audi_info()   # -- if you give input in __init__ then you have not to call and use super().__init__() to call parent init directly
# c1.base_info()
# c1.audi_info()
c1.full_info()