import os

import pandas as pd


def read_csv(path):
    exist = os.path.exists(path)
    if not exist:

        return []

    df = pd.read_csv(path, delimiter=";")
    rows = df.to_dict(orient="records")
    return rows


def read_excel(path):
    exist = os.path.exists(path)
    if not exist:

        return []

    df = pd.read_excel(path)
    rows = df.to_dict(orient="records")
    return rows
