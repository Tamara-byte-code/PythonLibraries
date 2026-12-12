import json
import os


def open_json(path):
    """
    Функция обработки Json файла
    :param path: Путь до файла json
    :return: Список транзакций
    """
    exist = os.path.exists(path)
    if not exist:
        return []
    with open(path, mode="r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except Exception as err:
            print(err)
            return []
    if len(data) == 0:
        return []

    if type(data) is not list:
        return []
    return data
