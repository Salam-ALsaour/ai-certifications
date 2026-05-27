import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("Searching transcript for missing function definitions...")

# We will search for steps where these functions were viewed or written, specifically looking for step content
# that contains the actual implementations.
targets = [
    "function toggleFavorite",
    "function toggleFavFilter",
    "function filterByQuick",
    "function toggleProviderFilter",
    "function toggleComparison",
    "function updateCompareDrawer",
    "function removeCompare",
    "function clearComparison",
    "function openComparisonModal",
    "function closeComparisonModal",
    "function handleOutsideClickComparison"
]

results = {}

for line in lines:
    try:
        step = json.loads(line)
        content = step.get('content', '')
        if not content:
            # Check tool_calls or other fields if content is empty
            tool_calls = step.get('tool_calls', [])
            content = str(tool_calls)
            
        for t in targets:
            if t in content:
                # Find the function implementation (from "function name(" to matching brace or next function)
                # To be simple and robust, let's grab a chunk of 4000 characters around the target
                match = re.search(re.escape(t) + r".*?\}", content, re.DOTALL)
                idx = content.find(t)
                if idx != -1:
                    chunk = content[idx:idx+2500]
                    if t not in results or len(chunk) > len(results[t]):
                        results[t] = chunk
    except Exception as e:
        pass

with open("scratch/restored_js_chunks.txt", "w", encoding="utf-8") as out:
    for t, chunk in results.items():
        out.write(f"=== RESTORED DEFINITION FOR: {t} ===\n")
        out.write(chunk + "\n")
        out.write("="*60 + "\n\n")

print(f"Extraction completed. Found {len(results)} functions out of {len(targets)}.")
