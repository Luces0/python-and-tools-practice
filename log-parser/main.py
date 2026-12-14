import re
import sys
from collections import Counter
from pathlib import Path


def average(data):
    if len(data) == 0:
        return None
    return round(sum(data) / len(data), 3)

def log_open():
    try:
        with open(Path(__file__).parent / "access.log", "r") as file:
            return file.read()
    except FileNotFoundError:
        print('File access.log not found')
        sys.exit(1)


data = log_open()

ip = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", data)
request_time = re.findall(r"\s\d+\.\d{3}", data)
request_time = [float(num) for num in request_time]
top_ten = Counter(ip).most_common(10)

average_time = average(request_time)

print(
    f"Top 10 ip addresses:\n{'\n'.join(f'{i[0]} -  {i[1]} requests ' for i in top_ten)}"
)
print(f"Average request time: {average_time} sec")
