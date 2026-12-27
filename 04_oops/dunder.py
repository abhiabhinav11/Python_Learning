# in dunder method both side 2-2 underscore like __str__

class Father:
    def __init__(self, father_name:str, bank_balance:int, phone_model:str):
        self.father_name = father_name
        self._bank_balance = bank_balance
        self.__phone_model = phone_model

    def __str__(self):  # it is the dunder method return in each obj print
        return (
            f"Father name = {self.father_name}\n"
            f"Father bank balance = {self._bank_balance}\n"
            f"Father phone model = {self.__phone_model}"
        )

a=Father("jp",200,"redmi")
print(a)
print()
b=Father("ab",500,"vivo")
print(b)
    