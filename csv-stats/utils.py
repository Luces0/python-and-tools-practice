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