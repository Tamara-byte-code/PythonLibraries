import logging

from settings import BASE_DIR


def get_logger(name):
    """
    Создание объекта логирования
    :param name: Имя модуля
    :return: логер
    """
    obj = logging.getLogger(name)
    obj.setLevel(logging.DEBUG)
    file_handler = logging.FileHandler(BASE_DIR + f"/logs/{name}.log", encoding="utf-8")
    file_formatter = logging.Formatter("%(asctime)s %(module)s %(levelname)s: %(message)s")
    file_handler.setFormatter(file_formatter)
    obj.addHandler(file_handler)
    return obj
