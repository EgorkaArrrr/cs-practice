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
    best = sorted(paths)[0]
    best_depth = best.count("/")
    for p in paths:
        d = p.count("/")
        if d > best_depth:
            best = p
            best_depth = d
        elif d == best_depth and p < best:
            best = p
    return best


def human_size(n_bytes):
    units = ["Б", "КБ", "МБ", "ГБ", "ТБ"]
    size = float(n_bytes)
    for unit in units:
        if size < 1024 or unit == "ТБ":
            if unit == "Б":
                return f"{int(size)} Б"
            return f"{size:.1f} {unit}"
        size /= 1024