import csv
from collections import Counter


def unique_umpires_from_matches(path):
    with open(path, "r") as f:
        umps = set()
        reader = csv.DictReader(f)
        for row in reader:
            u1 = row.get("umpire1").strip()
            u2 = row.get("umpire2").strip()
            if u1:
                umps.add(u1)
            if u2:
                umps.add(u2)
    return umps


def load_umpire_contry_map(path):
    m = {}
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            umpire_names = row.get("name").strip()
            umpire_contrys = row.get("country").strip()
            if umpire_names:
                m[umpire_names] = umpire_contrys
    return m


def foreign_umpires_by_country(matches_csv, umpire_country_csv):
    unique_umps = unique_umpires_from_matches(matches_csv)
    name_to_country = load_umpire_contry_map(umpire_country_csv)
    foreign_umpires = {}
    for ump_name in unique_umps:
        ump_country = name_to_country.get(ump_name).strip()
        if ump_country != "India":
            foreign_umpires[ump_name] = ump_country

    counts = Counter(foreign_umpires.values())
    items = sorted(counts.items(), key=lambda x: (-x[1], x))
    return items
