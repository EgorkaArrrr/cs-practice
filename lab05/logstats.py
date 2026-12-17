VALID_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line):
    line = line.strip()
    parts = line.split(" ", 2)
    if len(parts) < 2:
        raise ValueError("Некорректная строка")
    time = parts[0]
    level = parts[1]
    if level not in VALID_LEVELS:
        raise ValueError("Неизвестный уровень")
    if len(parts) < 3:
        raise ValueError("Некорректная строка")
    message = parts[2]
    return {"time": time, "level": level, "message": message}


def count_levels(lines):
    counts = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            event = parse_event(line)
            level = event["level"]
            counts[level] = counts.get(level, 0) + 1
        except ValueError:
            counts["BROKEN"] = counts.get("BROKEN", 0) + 1
    return counts


def top_errors(lines, n):
    error_counts = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            event = parse_event(line)
            if event["level"] == "ERROR":
                msg = event["message"]
                error_counts[msg] = error_counts.get(msg, 0) + 1
        except ValueError:
            continue
    sorted_errors = sorted(error_counts.items(), key=lambda x: (-x[1], x[0]))
    return [[msg, count] for msg, count in sorted_errors[:n]]


def format_report(counts, errors):
    report = "Отчёт по журналу\n\n"
    for level in sorted(counts):
        report += f"{level}: {counts[level]}\n"
    report += "\nЧастые ошибки:\n"
    for msg, count in errors:
        report += f"- {msg} — {count}\n"
    return report
