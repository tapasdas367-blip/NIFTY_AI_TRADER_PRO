from pathlib import Path

ROOT = Path(".")

fixed = 0

for file in ROOT.rglob("*.py"):

    try:
        text = file.read_text(encoding="utf-8")

        original = text

        lines = text.splitlines()

        cleaned = []

        for line in lines:

            s = line.strip()

            if s == "```python":
                continue

            if s == "```":
                continue

            cleaned.append(line)

        text = "\n".join(cleaned)

        if text != original:

            file.write_text(text, encoding="utf-8")

            print("Fixed:", file)

            fixed += 1

    except Exception as e:

        print(file, e)

print()

print("=" * 50)
print("TOTAL FILES FIXED:", fixed)
print("=" * 50)