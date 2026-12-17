from logstats import parse_event, count_levels, top_errors, format_report

filename = input()

with open(filename, encoding="utf-8") as f:
    counts = count_levels(f)

total = sum(counts.values())
errors = counts.get("ERROR", 0)
broken = counts.get("BROKEN", 0)

print(total)
print(errors)
print(broken)

with open(filename, encoding="utf-8") as f:
    errors_list = top_errors(f, 3)

report = format_report(counts, errors_list)

with open("report.txt", "w", encoding="utf-8") as f:
    f.write(report)
