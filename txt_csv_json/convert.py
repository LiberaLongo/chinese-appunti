
import csv
import json
import re
from pathlib import Path

# Cartelle
INPUT_DIR = Path("csv")
OUTPUT_DIR = Path("json")
ALL_OUTPUT = Path.home() / "Documents/KINDLE_DOCUMENTS/chinese.json"

OUTPUT_DIR.mkdir(exist_ok=True)

# Pattern dei file
FILE_PATTERN = re.compile(r"^c(\d{2})_(.+)\.csv$", re.IGNORECASE)

all_data = []

# Cerca i CSV delle lezioni
csv_files = sorted(INPUT_DIR.glob("c*.csv"))

for csv_file in csv_files:

    match = FILE_PATTERN.match(csv_file.name)

    if not match:
        print(f"Ignorato: {csv_file.name}")
        continue

    lesson_number = match.group(1)
    lesson_name = match.group(2)

    category = f"{lesson_number}_{lesson_name}"

    print(f"Processing: {csv_file.name}")

    lesson_data = []

    with csv_file.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as f:

        reader = csv.DictReader(f)

        for row in reader:
            row["category"] = category
            lesson_data.append(row)

    # JSON della singola lezione
    json_filename = "j" + csv_file.stem[1:] + ".json"
    output_file = OUTPUT_DIR / json_filename

    with output_file.open("w", encoding="utf-8") as f:
        json.dump(
            lesson_data,
            f,
            ensure_ascii=False,
            indent=2
        )

    all_data.extend(lesson_data)

# JSON complessivo

with ALL_OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(
        all_data,
        f,
        ensure_ascii=False,
        indent=2
    )

print()
print(f"Completato! Record totali: {len(all_data)}")
print(f"JSON complessivo: {ALL_OUTPUT}")

