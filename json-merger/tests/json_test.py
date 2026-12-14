from pathlib import Path

from main import json_merge, open_json

data1 = open_json(Path(__file__).parent.parent / "1.json")
data2 = open_json(Path(__file__).parent.parent / "2.json")
data3 = open_json(Path(__file__).parent.parent / "3.json")

def test_one_dict():
    assert json_merge(data1) == data1

def test_merge_empty_dict():
    assert json_merge({}) == {}

def test_merge_duplicate_keys():
    assert json_merge(data1, data2)['age'] == 17

def test_no_crossing():
    assert json_merge(data1, data3) == {
        "name": "Alice",
        "age": 28,
        "isActive": True,
        "roles": [
            "editor",
            "reviewer"
        ],
        "address": None
    }