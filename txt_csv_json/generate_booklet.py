
import json
import re
from pathlib import Path

INPUT = Path("chinese.json")
OUTPUT = Path("chinese-lessons.md")
STORIES_DIR = Path("stories")

with INPUT.open("r", encoding="utf-8") as f:
    vocabulary = json.load(f)

# Group vocabulary by category
lessons = {}

for word in vocabulary:
    category = word["category"]
    lessons.setdefault(category, []).append(word)

# Read stories and group them by the lesson
stories_after = {}

if STORIES_DIR.exists():
    for story_file in sorted(STORIES_DIR.glob("*.md")):
        content = story_file.read_text(encoding="utf-8")

        match = re.match(
            r"^\s*<!--\s*after:\s*([^\s]+)\s*-->\s*",
            content
        )

        if not match:
            print(f"WARNING: No 'after' category in {story_file}")
            continue

        category = match.group(1)
        story_content = content[match.end():].strip()

        stories_after.setdefault(category, []).append(story_content)

markdown = []

# Generate lessons and insert stories after their chosen lesson
for category in sorted(lessons):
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

    # Insert any stories assigned to this lesson
    for story in stories_after.pop(category, []):
        markdown.append("---")
        markdown.append("")
        markdown.append(story)
        markdown.append("")

# Report stories with categories that don't exist
for category in stories_after:
    print(f"WARNING: No matching lesson found for story after {category}")

OUTPUT.write_text("\n".join(markdown), encoding="utf-8")

print(f"Created {OUTPUT}")
print(f"Generated {len(lessons)} lessons")

