import csv, argparse
from utils import analyze_column

parser = argparse.ArgumentParser(description="CSV statistics")
parser.add_argument("file", help="Path to CSV file")
args = parser.parse_args()

with open(args.file, encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)

    column_names = reader.fieldnames
    data = {x: [] for x in column_names}

    for row in reader:
        for column in column_names:
            data[column].append(row[column])

result = {}

for column in data:
    result[column] = analyze_column(data[column])

print(
    f"{'Column':<20} {'Type':<10} {'Missing':>10} {'Min':>20} {'Max':>10} {'Mean':>12}"
)
print("-" * 88)

for column, stats in result.items():
    min_v = stats.get("min") if stats.get("min") is not None else "-"
    max_v = stats.get("max") if stats.get("max") is not None else "-"
    mean_v = f"{stats.get('mean'):.2f}" if stats.get("mean") is not None else "-"

    print(
        f"{column:<20} {stats.get('type'):<10} {stats.get('missing'):>10} \
          {min_v:>10} {max_v:>10} {mean_v:>12}"
    )
