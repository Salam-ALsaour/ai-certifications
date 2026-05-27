import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

found_blocks = []
for i, line in enumerate(lines):
    try:
        step = json.loads(line)
        content = str(step)
        if "filterByQuick" in content and ("function" in content or "const" in content or "let" in content):
            found_blocks.append((i, step.get('type'), content))
    except:
        pass

with open("scratch/transcript_search_results.txt", "w", encoding="utf-8") as out:
    out.write(f"Found {len(found_blocks)} occurrences in transcript:\n\n")
    for step_num, step_type, content in found_blocks:
        out.write(f"=== STEP {step_num} (Type: {step_type}) ===\n")
        # Find any matching snippets with filterByQuick and write them
        # Let's print sections of content matching filterByQuick
        for match in re.finditer(r"filterByQuick", content):
            start = max(0, match.start() - 200)
            end = min(len(content), match.end() + 600)
            out.write(f"Snippet:\n{content[start:end]}\n")
            out.write("-" * 30 + "\n")
        out.write("=" * 60 + "\n\n")

print(f"Done. Found {len(found_blocks)} occurrences of filterByQuick in transcript.")
