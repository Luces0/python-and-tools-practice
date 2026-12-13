import csv

def is_int (data):
    if data == []:
        return False
    
    for value in data:
        try:
            int(value)
        except ValueError:
            return False
    return True

def is_float(data):
    if data == []:
        return False

    for value in data:
        try:
            float(value)
        except ValueError:
            return False
    return True

with open(r"C:\Projects\Assets\employee_dataset.csv", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    column_names = reader.fieldnames
    data = {x : [] for x in column_names}

    for row in reader:
        for column in column_names:
            data[column].append(row[column])

    #print(data)

