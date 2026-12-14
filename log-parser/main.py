import re
import sys
from collections import Counter
from pathlib import Path


def average(data):
    if not data:
        return None
    return round(sum(data) / len(data), 3)


def read_log():
    try:
        with open(Path(__file__).parent / "access.log", "r", encoding="utf-8") as file:
            ip = []
            request_time = []

            ip_pattern = re.compile(r"\d{1,3}(?:\.\d{1,3}){3}")
            req_pattern = re.compile(r"\d+\.\d{3}")

            for line in file:
                ip_match = ip_pattern.search(line)
                req_match = req_pattern.findall(line)

                if ip_match:
                    ip.append(ip_match.group())

                if req_match:
                    request_time.append(float(req_match[-1]))
            return ip, request_time

    except FileNotFoundError:
        print("File access.log not found")
        sys.exit(1)


ip, request_time = read_log()
top_ten = Counter(ip).most_common(10)

average_time = average(request_time)

print(
    f"Top 10 ip addresses:\n{'\n'.join(f'{address} - {count} requests' for address, count in top_ten)}"
)
print(f"Average request time: {average_time} sec")
