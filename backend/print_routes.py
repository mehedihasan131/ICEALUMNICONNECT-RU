import sys
sys.path.append(r"D:/project/veryfinal/AC/backend")
from app import app
rules = sorted([f"{sorted(list(r.methods))} {r.rule}" for r in app.url_map.iter_rules()])
for r in rules:
    print(r)
