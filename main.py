from src.external_api import convert_data
from src.utils import open_json

if __name__ == "__main__":

    d = open_json(r"C:\Users\user\PycharmProjects\PythonLibraries\data\operations.json")
    print(d)
    for i in d[:2]:
        s = convert_data(i)
        print(s)
