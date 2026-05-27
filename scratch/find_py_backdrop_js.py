file_path = "scratch/build_html.py"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

found = False
for i, line in enumerate(lines):
    if "function toggleMobileSidebar" in line:
        found = True
        start = max(0, i - 5)
        end = min(len(lines), i + 20)
        with open("scratch/py_backdrop_js_context.txt", "w", encoding="utf-8") as out:
            for idx in range(start, end):
                out.write(f"Line {idx+1}: {lines[idx]}")
        break

if not found:
    with open("scratch/py_backdrop_js_context.txt", "w", encoding="utf-8") as out:
        out.write("function toggleMobileSidebar NOT found in python script!\n")
