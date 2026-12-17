def count_by_extension(paths):
    result = {}
    for p in paths:
        name = p.split("/")[-1]
        if "." in name:
            ext = name.split(".")[-1].lower()
        else:
            ext = ""
        result[ext] = result.get(ext, 0) + 1
    return result


def deepest_path(paths):
    if not paths:
        return ""
    best = paths[0]
    best_count = best.count("/")
    for p in paths[1:]:
        c = p.count("/")
        if c > best_count or (c == best_count and p < best):
            best = p
            best_count = c
    return best


def human_size(n_bytes):
    units = ["Б", "КБ", "МБ", "ГБ", "ТБ"]
    value = float(n_bytes)
    for u in units:
        if value < 1024 or u == "ТБ":
            if u == "Б":
                return f"{int(value)} {u}"
            else:
                return f"{value:.1f} {u}"
        value /= 1024