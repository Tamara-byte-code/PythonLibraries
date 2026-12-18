import json
import os

from src.logger import get_logger

logger = get_logger(__name__)


def open_json(path):
    """
    Функция обработки Json файла
    :param path: Путь до файла json
    :return: Список транзакций
    """
    exist = os.path.exists(path)
    if not exist:
        logger.error("файл не найден")
        return []
    with open(path, mode="r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except Exception as err:
            logger.error(str(err))
            return []
    if len(data) == 0:
        logger.error("файл пуст")
        return []

    if type(data) is not list:
        logger.error("в файле не список")
        return []
    logger.info("файл прочитан")
    return data
