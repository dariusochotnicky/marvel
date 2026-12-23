import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "marvel_db.json"
VALID_PTS = {10, 15, 30, 60, 85, 100}


def main():
    data = json.loads(DB_PATH.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    seen = set()
    errors = []

    for i, e in enumerate(entries, 1):
        name = e.get("name", "").strip()
        if not name:
            errors.append(f"#{i}: missing name")
            continue
        key = name.lower()
        if key in seen:
            errors.append(f"#{i}: duplicate name '{name}'")
        seen.add(key)

        if not e.get("categories"):
            errors.append(f"#{i} ({name}): empty categories")
        if e.get("pts") not in VALID_PTS:
            errors.append(f"#{i} ({name}): invalid pts '{e.get('pts')}'")

    if errors:
        print(f"Found {len(errors)} errors:")
        for err in errors:
            print(" -", err)
        raise SystemExit(1)

    print(f"OK: {len(entries)} valid entries, no duplicates.")


if __name__ == "__main__":
    main()
