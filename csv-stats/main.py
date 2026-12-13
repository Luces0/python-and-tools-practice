import csv
from utils import is_float, is_int


with open(r"C:\Projects\Assets\employee_dataset.csv", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    column_names = reader.fieldnames
    data = {x : [] for x in column_names}

    for row in reader:
        for column in column_names:
            data[column].append(row[column])

    #print(data)