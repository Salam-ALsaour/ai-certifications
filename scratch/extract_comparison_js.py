import json

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for idx, line in enumerate(f):
        if "function toggleComparison" in line:
            print(f"Line {idx+1} matches function toggleComparison! length = {len(line)}")
            pos = line.find("function toggleComparison")
            start = pos
            end = min(len(line), pos + 10000)
            
            # Clean up JSON escapes
            snippet = line[start:end]
            snippet = snippet.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
            
            with open(f"scratch/comparison_js_{idx+1}.txt", "w", encoding="utf-8") as out:
                out.write(snippet)
            print(f"  -> Saved snippet to scratch/comparison_js_{idx+1}.txt")
