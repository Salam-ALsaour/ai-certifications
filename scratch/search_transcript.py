import json
import re

transcript_path = r'C:\Users\salam\.gemini\antigravity\brain\24f70bdc-749e-47c9-9637-e3f8bd9aa690\.system_generated\logs\transcript.jsonl'

with open(transcript_path, 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        try:
            step = json.loads(line)
            content = str(step)
            if 'build_html.py' in content:
                step_type = step.get('type')
                tool_calls = step.get('tool_calls', [])
                print(f"Step {i}: type={step_type}, tools={[t.get('name') for t in tool_calls if t]}")
                # If there's a write_to_file call, let's inspect it
                for t in tool_calls:
                    if t and t.get('name') == 'write_to_file':
                        args = t.get('arguments', {})
                        if 'build_html.py' in args.get('TargetFile', ''):
                            print(f"  -> write_to_file TargetFile={args.get('TargetFile')}, CodeContent length={len(args.get('CodeContent', ''))}")
        except Exception as e:
            pass
