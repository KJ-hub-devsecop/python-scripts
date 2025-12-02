import re
import os

pattern = re.compile(r"(password|secret|apikey|token)", re.I)

for root, dirs, files in os.walk("."):
    for file in files:
        path = os.path.join(root, file)
        with open(path, errors="ignore") as f:
            for line in f:
                if pattern.search(line):
                    print(f"Possible secret: {path} → {line.strip()}")
