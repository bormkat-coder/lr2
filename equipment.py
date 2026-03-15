class Equipment:

    def __init__(self, name, eq_type):

        self.__name = name

        self.__type = eq_type

        self.__main_protection = None

        self.__reserve_protection = None


    #геттеры

    def get_name(self):
        return self.__name


    def get_type(self):
        return self.__type


    def get_main_protection(self):
        return self.__main_protection


    def get_reserve_protection(self):
        return self.__reserve_protection


    # сеттеры

    def set_main_protection(self, protection):
        self.__main_protection = protection


    def set_reserve_protection(self, protection):
        self.__reserve_protection = protection
