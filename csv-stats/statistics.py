def mean_f(data):
    res = 0

    for value in data:
        res += value

    res /= len(data)

    return res


def max_f(data):
    max_value = data[0]

    for i in range(1, len(data)):
        if data[i] > max_value:
            max_value = data[i]

    return max_value


def min_f(data):
    min_value = data[0]

    for i in range(1, len(data)):
        if data[i] < min_value:
            min_value = data[i]

    return min_value
