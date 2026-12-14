import re
from collections import Counter


def average(data):
    if len(data) == 0:
        return 0
    return round(sum(data) / len(data), 3)


with open(r"C:\Projects\python-and-tools-practice\log-parser\access.log", "r") as file:
    data = file.read()

ip = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", data)
request_time = re.findall(r"\d+\.\d{3}", data)
request_time = [float(num) for num in request_time]
counts = Counter(ip)
top_ten = counts.most_common(10)

average_time = average(request_time)

print(
    f"Top 10 ip addresses:\n{'\n'.join(f'{i[0]} -  {i[1]} requests ' for i in top_ten)}"
)
print(f"Average request time: {average_time} sec")
