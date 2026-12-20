from src.masks import get_mask_account
from src.reader_csv_excel import read_excel

if __name__ == "__main__":
    # read_csv('data/transactions.csv')
    get_mask_account('123456789')

    print(read_excel("data/transactions_excel.xlsx"))
