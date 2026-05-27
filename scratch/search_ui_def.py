import json

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for idx, line in enumerate(f):
        if "function updateComparisonUI" in line:
            print(f"Line {idx+1} matches function updateComparisonUI! length = {len(line)}")
            pos = line.find("function updateComparisonUI")
            start = max(0, pos - 100)
            end = min(len(line), pos + 2500)
            with open(f"scratch/ui_def_restored_{idx+1}.txt", "w", encoding="utf-8") as out:
                out.write(line[start:end])
            print(f"  -> Saved match snippet to scratch/ui_def_restored_{idx+1}.txt")
