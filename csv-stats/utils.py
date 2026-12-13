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

def is_bool(data):
    if data == []:
        return False
    
    for value in data:
        if value not in ('True','False'):
            return False
    return True

def get_column_type(data):
    if is_bool(data):
        return 'bool'
    elif is_int(data):
        return 'int'
    elif is_float(data):
        return 'float'
    else:
        return 'str'