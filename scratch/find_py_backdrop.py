file_path = "scratch/build_html.py"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if "toggleMobileSidebar" in line:
        start = max(0, i - 5)
        end = min(len(lines), i + 15)
        with open("scratch/py_backdrop_context.txt", "w", encoding="utf-8") as out:
            for idx in range(start, end):
                out.write(f"Line {idx+1}: {lines[idx]}")
        break
