import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

best_idx = -1
max_len = 0

with open(transcript_path, 'r', encoding='utf-8') as f:
    for idx, line in enumerate(f):
        if "favorites.push" in line:
            line_len = len(line)
            if line_len > max_len:
                max_len = line_len
                best_idx = idx

print(f"Largest raw line with favorites.push is index {best_idx} (Step {best_idx+1}) with length {max_len}")

if best_idx != -1:
    with open(transcript_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    best_line = lines[best_idx]
    
    with open("scratch/mega_raw_line.txt", "w", encoding="utf-8") as out:
        out.write(best_line)
    print("Successfully wrote mega raw line to scratch/mega_raw_line.txt")
