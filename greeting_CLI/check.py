import sys
from pathlib import Path

print("Текущая папка:", Path.cwd())
print("Пути поиска Python:")

for path in sys.path:
    print(path)