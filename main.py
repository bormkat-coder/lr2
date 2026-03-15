import json
import logging
import random

from equipment import Equipment
from protection import Protection
from fault import Fault
from trip_breakers import BreakerControl

#логирование
logging.basicConfig(
    filename="events.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    encoding="utf-8"
)

# загрузка JSON

with open("config.json") as file:
    data = json.load(file)

#создание оборудования

def create_equipment(name, eq_type):

    equipment = Equipment(name, eq_type)

    main = Protection(
        data["protection"]["main_protection"]["setpoint"],
        0,
        data["protection"]["main_protection"]["fail_probability"]
    )

    reserve = Protection(
        data["protection"]["reserve_protection"]["setpoint"],
        data["protection"]["reserve_protection"]["delay"],
        data["protection"]["reserve_protection"]["fail_probability"]
    )

    equipment.set_main_protection(main)
    equipment.set_reserve_protection(reserve)

    return equipment

#соединим трансформатор с шиной
transformer_bus = {}

for tr in data["transformers"]:
    transformer_bus[tr["name"]] = tr["hv_bus"]

#проверка выключателей
breaker_control = BreakerControl(
    data["breakers"],
    transformer_bus
)

# счетчик времени

time_counter = 0
iteration = 0

# создание списка оборудования
equipment_list = []

# линии
for line in data["lines"]:
    equipment_list.append(
        create_equipment(line["name"], "line")
    )

# трансформаторы
for tr in data["transformers"]:
    equipment_list.append(
        create_equipment(tr["name"], "transformer")
    )
#шины
for bus in data["busbars"]:
    equipment_list.append(
        create_equipment(bus["name"], "busbar")
    )

while iteration < 15:

    time_counter += 1

    logging.info(f"Итерация {iteration+1}")

    # случайный объект
    equipment = random.choice(equipment_list)

    fault = Fault(
        equipment.get_name(),
        equipment.get_type()
    )

    fault_type, current = fault.generate_fault()

    logging.info(f"КЗ на {equipment.get_name()}, тип {fault_type}, ток {current} А")

    result = equipment.get_main_protection().check(current)

    if result == "trip":

        logging.info("Сработала основная защита")
        breaker_control.trip_breakers(equipment)

    else:

        if result == "fail":
            logging.info("Отказ основной защиты")

        # проверяем резервную в любом случае
        reserve_result = equipment.get_reserve_protection().check(current)

        if reserve_result == "trip":

            logging.info("Сработала резервная защита")
            breaker_control.trip_breakers(equipment)

        elif reserve_result == "fail":

            logging.info("Отказ резервной защиты")

        else:

            logging.info("Защита не сработала")

    iteration += 1
