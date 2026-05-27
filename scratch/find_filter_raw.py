transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for idx, line in enumerate(f):
        if "function filterByQuick" in line or "filterByQuick(stat)" in line:
            print(f"Line {idx+1} matches!")
            # Grab 1000 characters before and after the match
            pos = line.find("filterByQuick")
            start = max(0, pos - 1000)
            end = min(len(line), pos + 2000)
            with open(f"scratch/filter_raw_{idx+1}.txt", "w", encoding="utf-8") as out:
                out.write(line[start:end])
            print(f"Written raw snippet to scratch/filter_raw_{idx+1}.txt")
