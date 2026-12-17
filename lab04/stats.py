def parse_record(line: str) -> dict:
    parts = line.split(";")
    if len(parts) != 3:
        raise ValueError("Нужно 3 поля через точку с запятой")
    city, temp, date = parts[0].strip(), parts[1].strip(), parts[2].strip()
    if not city or not date:
        raise ValueError("Город или дата пустые")
    try:
        temp = float(temp.replace(",", "."))
    except ValueError:
        raise ValueError(f"Температура '{temp}' — не число")
    return {"city": city, "temperature": temp, "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    result = []
    for line in lines:
        if line.strip() == "":
            continue
        try:
            result.append(parse_record(line))
        except ValueError:
            continue
    return result


def average_by_city(records: list[dict]) -> dict:
    total = {}
    count = {}
    for r in records:
        city = r["city"]
        total[city] = total.get(city, 0) + r["temperature"]
        count[city] = count.get(city, 0) + 1
    return {city: round(total[city] / count[city], 1) for city in total}


def warmest_city(records: list[dict]) -> str:
    avg = average_by_city(records)
    best = ""
    for city in avg:
        if best == "" or avg[city] > avg[best] or (avg[city] == avg[best] and city < best):
            best = city
    return best