file_path = "scratch/build_html.py"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines[:1000]):
    if '"""' in line or "'''" in line or "html = " in line or "html_template" in line:
        print(f"Line {i+1}: {line.strip()}")
        # Write context around it
        start = max(0, i - 5)
        end = min(len(lines), i + 20)
        with open("scratch/template_start_context.txt", "w", encoding="utf-8") as out:
            for idx in range(start, end):
                out.write(f"Line {idx+1}: {lines[idx]}")
        break
