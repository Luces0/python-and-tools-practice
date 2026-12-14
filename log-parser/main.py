import re
from collections import Counter

with open(r"C:\Projects\python-and-tools-practice\log-parser\access.log", "r") as file:
    data = file.read()

ip = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", data)
request_time = re.findall(r"\d+\.\d{3}", data)
request_time = [float(num) for num in request_time]
counts = Counter(ip)
top_ten = counts.most_common(10)

mean_time = round(sum(request_time) / len(request_time), 3)

print(
    f"Top 10 ip adresses:\n{'\n'.join(f'{top_ten[i][0]} -  {top_ten[i][1]} requests ' for i in range(len(top_ten)))}"
)
print(
    f"Average request time: {mean_time} sec"
)