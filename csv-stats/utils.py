from statistics import mean_f, max_f, min_f

def is_int (data):
    if data == []:
        return False
    
    for value in data:
        
        if value == "":
            continue
        try:
            int(value)
        except ValueError:
            return False
        
    return True

def is_float(data):
    if data == []:
        return False

    for value in data:
        if value == "":
            continue
        try:
            float(value)
        except ValueError:
            return False
        
    return True

def is_bool(data):
    if data == []:
        return False
    
    for value in data:
        if value == "":
            continue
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

def count_missing(data):
    res = 0

    for value in data:
        if value == "" or value is None:
            res += 1

    return res

def transform_data(data):
    column_type = get_column_type(data)
    if column_type == 'int':

        for i in range(len(data)):
            try:
                data[i] = int(data[i])
            except ValueError:
                data[i] = None

    elif column_type == 'float':
        for i in range(len(data)):
            try:
                data[i] = float(data[i])
            except ValueError:
                data[i] = None

def analyze_column(data):
    d_type = get_column_type(data)

    if d_type in ('int','float'):
        transform_data(data)
        result = {'type' : d_type, 
                  'missing' : count_missing(data),
                  'min' : min_f(data),
                  'max' : max_f(data),
                  'mean' : mean_f(data)
                  }
    else:
        result = {'type' : d_type, 
                  'missing' : count_missing(data)}
        
    return result