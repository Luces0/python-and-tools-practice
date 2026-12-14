from main import json_merge


def test_one_dict():
    assert json_merge({"name": "Kate"}) == {"name": "Kate"}


def test_merge_empty_dict():
    assert json_merge({}) == {}


def test_merge_duplicate_keys():
    assert json_merge({"age": 25}, {"age": 30}, {"age": 17}) == {"age": 17}


def test_no_crossing():
    assert json_merge({"name": "Kate"}, {"age": 25}) == {"name": "Kate", "age": 25}


def test_no_arguments():
    assert json_merge() == {}


def test_different_value_types():
    assert json_merge({"age": "25"}, {"age": 25}) == {"age": 25}
