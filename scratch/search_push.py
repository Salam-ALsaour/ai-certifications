import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for idx, line in enumerate(f):
        if "favorites.push" in line:
            print(f"Line {idx+1} matches favorites.push!")
            pos = line.find("favorites.push")
            start = max(0, pos - 1500)
            end = min(len(line), pos + 3000)
            with open(f"scratch/full_js_restored_{idx+1}.txt", "w", encoding="utf-8") as out:
                out.write(line[start:end])
            print(f"  -> Saved match snippet to scratch/full_js_restored_{idx+1}.txt")
