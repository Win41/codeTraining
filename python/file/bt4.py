# Đọc dữ liệu CSV (dùng csv module).
import csv

def read_csv(filename = 'data.csv'):
    with open(filename, 'r', encoding = 'utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
def read_csv_dict(filename = 'data.csv'):
    with open(filename, 'r', encoding = 'utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(row)


read_csv('data.csv')
read_csv_dict('data.csv')
