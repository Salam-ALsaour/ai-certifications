import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for idx, line in enumerate(f):
        try:
            step = json.loads(line)
            content = str(step)
            # Check if this step has multiple of our target functions
            count = sum(1 for fn in ["toggleFavorite", "filterByQuick", "toggleProviderFilter", "toggleComparison", "updateCompareDrawer", "openComparisonModal"] if fn in content)
            if count >= 5:
                print(f"Step {idx+1} has {count} target functions!")
                # Let's write the entire step content to a file to inspect
                with open(f"scratch/full_step_{idx+1}.txt", "w", encoding="utf-8") as out:
                    out.write(content)
                print(f"  -> Saved full step {idx+1} to scratch/full_step_{idx+1}.txt")
        except:
            pass
