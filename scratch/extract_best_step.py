import json
import os

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Let's search all lines in transcript.jsonl that contain "favorites.push"
# and look at their length and see which one has the largest content!
best_idx = -1
max_len = 0
for idx, line in enumerate(lines):
    if "favorites.push" in line:
        try:
            step = json.loads(line)
            # Stringify the whole step to see total size
            step_str = str(step)
            if len(step_str) > max_len:
                max_len = len(step_str)
                best_idx = idx
        except:
            pass

print(f"Largest step with favorites.push is index {best_idx} (Step {best_idx+1}) with length {max_len}")

# Let's extract the full text from the best step!
if best_idx != -1:
    step = json.loads(lines[best_idx])
    # The actual content could be in content, or inside tool_calls -> arguments -> CodeContent / ReplacementContent
    content = step.get('content', '') or ""
    tool_calls = step.get('tool_calls', []) or []
    
    # Let's dump all text parts we can find to a file
    with open("scratch/best_raw_step_content.txt", "w", encoding="utf-8") as out:
        out.write(f"STEP INDEX: {best_idx}\n")
        out.write(f"TYPE: {step.get('type')}\n")
        out.write("--- CONTENT ---\n")
        out.write(content + "\n")
        out.write("--- TOOL CALLS ---\n")
        out.write(json.dumps(tool_calls, indent=2, ensure_ascii=False) + "\n")
        
    print("Saved best raw step content to scratch/best_raw_step_content.txt")
