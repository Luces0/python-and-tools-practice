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