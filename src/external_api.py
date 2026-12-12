import os

import requests
from dotenv import load_dotenv

load_dotenv()


def convert_data(transaction):
    """
     Конвертация валюты
    :param transaction: Транзакция
    :return: Результат перевода валюты в рубли
    """
    amount = transaction["operationAmount"]["amount"]
    currency_code = transaction["operationAmount"]["currency"]["code"]
    if currency_code == "RUB":
        return float(amount)

    url = f"""
    https://api.apilayer.com/exchangerates_data/convert?to=RUB&from={currency_code}&amount={amount}
    """

    headers = {"apikey": os.getenv("API")}

    response = requests.get(url, headers=headers)

    status_code = response.status_code
    if status_code == 200:
        data = response.json()
        return float(data["result"])
    return 0
