import random


class Fault:

    def __init__(self, object_name, object_type):

        self.__object_name = object_name
        self.__object_type = object_type

        self.__type = None
        self.__current = 0

        #геттеры

    def get_object_name(self):
        return self.__object_name

    def get_object_type(self):
        return self.__object_type

    def get_fault_type(self):
        return self.__type

    def get_current(self):
        return self.__current

        # сеттеры

    def set_object_name(self, value):
        self.__object_name = value

    def set_object_type(self, value):
        self.__object_type = value

    def generate_fault(self): #функция генерации КЗ

        # список возможных КЗ
        fault_types = [
            "three_phase",
            "two_phase",
            "one_phase"
        ]

        # витковое только для трансформатора
        if self.__object_type == "transformer":
            fault_types.append("turn_to_turn")

        # случайный тип КЗ
        self.__type = random.choice(fault_types)

        # базовый уровень тока КЗ для подстанции 330-750 кВ
        base_fault_current = random.randint(45000, 63000)

        if self.__type == "three_phase":

            self.current = base_fault_current


        elif self.__type == "two_phase":

            self.current = int(base_fault_current * random.uniform(0.7, 0.9))


        elif self.__type == "one_phase":

            self.current = int(base_fault_current * random.uniform(0.5, 0.7))


        elif self.__type == "turn_to_turn":

            self.current = int(base_fault_current * random.uniform(0.2, 0.4))

        return self.__type, self.current

"""
#тест
fault = Fault("Line_HV_1", "line")

fault_type, current = fault.generate_fault()

print("Объект:", fault.get_object_name())
print("Тип КЗ:", fault_type)
print("Ток КЗ:", current)
"""