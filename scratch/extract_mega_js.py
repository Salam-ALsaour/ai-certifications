import json

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Line 707 is index 706 (0-indexed)
target_line = lines[706]
step = json.loads(target_line)
content = step.get('content', '') or str(step)

pos = content.find("favorites.push")
if pos != -1:
    # Grab 25,000 characters starting from 1500 chars before favorites.push
    start = max(0, pos - 1500)
    end = min(len(content), pos + 25000)
    
    # Clean up JSON-escaped characters
    js_text = content[start:end]
    js_text = js_text.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
    
    with open("scratch/mega_restored_js.js", "w", encoding="utf-8") as out:
        out.write(js_text)
    print("Successfully wrote mega JS block to scratch/mega_restored_js.js!")
else:
    print("Could not find favorites.push in line 707!")
