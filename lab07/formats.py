import json


def csv_to_records(text: str) -> list[dict]:
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return []
    header = [part.strip() for part in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        parts = [part.strip() for part in line.split(",")]
        records.append(dict(zip(header, parts)))
    return records


def parse_settings(lines: list[str]) -> dict:
    def convert(value: str):
        if value == "true" or value == "yes":
            return True
        if value == "false" or value == "no":
            return False
        try:
            return int(value)
        except ValueError:
            pass
        try:
            return float(value)
        except ValueError:
            pass
        return value

    result = {}
    current_list = None
    for raw in lines:
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line.startswith("-"):
            if current_list is not None:
                current_list.append(convert(line[1:].strip()))
            continue
        key, _, rest = line.partition(":")
        key = key.strip()
        rest = rest.strip()
        if rest == "":
            current_list = []
            result[key] = current_list
        else:
            current_list = None
            result[key] = convert(rest)
    return result


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    result = []
    for row in rows:
        info = extra.get(row.get(key), {})
        merged = dict(info)
        merged.update(row)
        result.append(merged)
    return result


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)
