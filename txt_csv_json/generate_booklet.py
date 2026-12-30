
import json
import re
from pathlib import Path

INPUT = Path("chinese.json")
OUTPUT = Path("chinese-lessons.md")

with INPUT.open("r", encoding="utf-8") as f:
    vocabulary = json.load(f)

# Group vocabulary by category
lessons = {}

for word in vocabulary:
    category = word["category"]
    lessons.setdefault(category, []).append(word)

markdown = []

for category in sorted(lessons):
    # Extract lesson number and title from e.g. "01_hello"
    match = re.match(r"^(\d+)_(.+)$", category)

    if match:
        number = int(match.group(1))
        title = match.group(2).replace("_", " ").title()
    else:
        number = None
        title = category.replace("_", " ").title()

    heading = f"Lesson {number} — {title}" if number else title
    markdown.append(f"# {heading}\n")

    markdown.append("| Chinese | Pinyin | English |")
    markdown.append("|:---:|:---:|:---:|")

    for word in lessons[category]:
        chinese = word["chinese"]
        pinyin = word["pinyin"]
        english = word["english"].replace("|", "\\|")

        markdown.append(f"| {chinese} | {pinyin} | {english} |")

    markdown.append("")
    markdown.append("---")
    markdown.append("")

OUTPUT.write_text("\n".join(markdown), encoding="utf-8")

print(f"Created {OUTPUT}")
print(f"Generated {len(lessons)} lessons")
 
