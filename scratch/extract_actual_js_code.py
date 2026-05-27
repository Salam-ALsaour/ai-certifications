import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

targets = [
    "function toggleFavorite",
    "function toggleFavFilter",
    "function filterByQuick",
    "function toggleProviderFilter",
    "function toggleSupportFilter",
    "function toggleClassificationFilter",
    "function toggleComparison",
    "function updateCompareDrawer",
    "function removeCompare",
    "function clearComparison",
    "function openComparisonModal",
    "function closeComparisonModal",
    "function handleOutsideClickComparison"
]

with open("scratch/raw_javascript_restoration.txt", "w", encoding="utf-8") as out:
    for target in targets:
        out.write(f"=========================================\n")
        out.write(f"TARGET: {target}\n")
        out.write(f"=========================================\n")
        
        found_any = False
        for idx, line in enumerate(lines):
            if target in line and "Line " not in line and "line_number" not in line:
                pos = line.find(target)
                snippet = line[pos:pos+2500]
                snippet = snippet.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
                
                # Check if it has real code (e.g. contains localStorage or document.getElementById or comparedCerts)
                if "{" in snippet:
                    out.write(f"--- MATCH IN STEP {idx+1} ---\n")
                    out.write(snippet[:1200] + "\n")
                    out.write("-" * 40 + "\n")
                    found_any = True
                    break
        if not found_any:
            # If no clean matches without Line, let's just grab any match with target
            for idx, line in enumerate(lines):
                if target in line:
                    pos = line.find(target)
                    snippet = line[pos:pos+2500]
                    snippet = snippet.replace("\\n", "\n").replace("\\t", "\t").replace('\\"', '"')
                    out.write(f"--- ANY MATCH IN STEP {idx+1} ---\n")
                    out.write(snippet[:1200] + "\n")
                    out.write("-" * 40 + "\n")
                    break

print("Done. Saved raw restored JS to scratch/raw_javascript_restoration.txt")
