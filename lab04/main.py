import sys
from stats import average_by_city, read_valid, warmest_city

lines = sys.stdin.read().splitlines()
valid = read_valid(lines)
errors = len(lines) - len(valid) - sum(1 for l in lines if l.strip() == "")

print(len(valid))
print(errors)
if valid:
    best = warmest_city(valid)
    avg = average_by_city(valid)
    print(f"{avg[best]:.1f}")
else:
    print(0)