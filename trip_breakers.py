import logging


class BreakerControl:

    def __init__(self, breakers, transformer_bus):
        self.__breakers = breakers
        self.__transformer_bus = transformer_bus


    # -------- геттеры --------

    def get_breakers(self):
        return self.__breakers


    def get_transformer_bus(self):
        return self.__transformer_bus


    # -------- сеттеры --------

    def set_breakers(self, breakers):
        self.__breakers = breakers


    def set_transformer_bus(self, transformer_bus):
        self.__transformer_bus = transformer_bus


    # -------- отключение выключателей --------

    def trip_breakers(self, equipment):

        for br in self.__breakers:

            if equipment.get_type() == "busbar":
                if equipment.get_name() in br["connects"]:
                    logging.info(f"Отключен выключатель {br['name']}")

            elif equipment.get_type() == "transformer":
                bus = self.__transformer_bus[equipment.get_name()]
                if bus in br["connects"]:
                    logging.info(f"Отключен выключатель {br['name']}")

            else:  # линия
                if equipment.get_name() in br["connects"]:
                    logging.info(f"Отключен выключатель {br['name']}")

