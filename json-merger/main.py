import json


def json_merge(*args):
    merged_json = {}
    for value in args:
        merged_json |= value
    return merged_json


def open_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


data = open_json(r"C:\Projects\python-and-tools-practice\json-merger\1.json")
data2 = open_json(r"C:\Projects\python-and-tools-practice\json-merger\2.json")

print(data, data2, json_merge(data), sep="\n")

# with open('3.json', 'w') as f:
#    json.dump(data3, f)
