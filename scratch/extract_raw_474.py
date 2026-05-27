import json

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Line 474 is index 473 (0-indexed)
step = json.loads(lines[473])
content = step.get('content', '') or str(step)

# Clean up escapes
content = content.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')

with open("scratch/raw_js_restored_474.txt", "w", encoding="utf-8") as out:
    out.write(content)

print("Saved raw content of line 474 to scratch/raw_js_restored_474.txt")
