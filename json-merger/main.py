import json

def open_json(path):
   with open(path, "r", encoding="utf-8") as file:
    return json.load(file)

data = open_json(r"C:\Projects\python-and-tools-practice\json-merger\1.json")
data2 = open_json(r"C:\Projects\python-and-tools-practice\json-merger\2.json")

data3 = data | data2

with open('3.json', 'w') as f:
    json.dump(data3, f)