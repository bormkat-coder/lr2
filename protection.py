import random
import time


class Protection:

    def __init__(self, setpoint, delay, fail_probability):
        # закрытые переменные (инкапсуляция)
        self.__setpoint = setpoint
        self.__delay = delay
        self.__fail_probability = fail_probability

        # геттер для уставки
    def get_setpoint(self):
        return self.__setpoint

        # сеттер для уставки
    def set_setpoint(self, value):
        self.__setpoint = value

        # геттер для задержки
    def get_delay(self):
        return self.__delay

        # сеттер для задержки
    def set_delay(self, value):
        self.__delay = value

        # геттер вероятности отказа
    def get_fail_probability(self):
        return self.__fail_probability

        # сеттер вероятности отказа
    def set_fail_probability(self, value):
        self.__fail_probability = value

    def check(self, current):
        # функция проверки работы защиты

        # проверяем превышение уставки
        if current < self.__setpoint:
            return "no_trip"

        # проверяем отказ защиты
        fail = random.randint(0, 100)

        if fail < self.__fail_probability:
            return "fail"

        # выдержка времени
        time.sleep(self.__delay / 1000)

        return "trip"