VALID_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR"}


def parse_event(line):
    parts = line.split(" ", 2)
    if len(parts) < 3:
        raise ValueError("Некорректная строка")
    time, level, message = parts
    if level not in VALID_LEVELS:
        raise ValueError("Неизвестный уровень")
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
