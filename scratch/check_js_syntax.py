import re
import subprocess

html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

scripts = re.findall(r'<script>(.*?)</script>', content, re.DOTALL)

if not scripts:
    with open("scratch/syntax_errors.txt", "w", encoding="utf-8") as out:
        out.write("No script tags found!\n")
    exit(0)

js_content = scripts[0]

with open("scratch/temp_check.js", "w", encoding="utf-8") as f:
    f.write(js_content)

result = subprocess.run(["node", "-c", "scratch/temp_check.js"], capture_output=True)

stderr_str = result.stderr.decode('utf-8', errors='ignore')
stdout_str = result.stdout.decode('utf-8', errors='ignore')

with open("scratch/syntax_errors.txt", "w", encoding="utf-8") as out:
    if result.returncode == 0:
        out.write("No JavaScript syntax errors found!\n")
    else:
        out.write("JavaScript Syntax Error found:\n")
        out.write(stderr_str + "\n")

print("Saved syntax check results to scratch/syntax_errors.txt")
