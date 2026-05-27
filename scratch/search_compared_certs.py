with open("scratch/real_comparison_funcs_1416.txt", "r", encoding="utf-8") as f:
    content = f.read()

# Search for comparedCerts and show chunks
import re
matches = [m.start() for m in re.finditer("comparedCerts", content)]
print(f"Found {len(matches)} occurrences of comparedCerts in real_comparison_funcs_1416.txt")

with open("scratch/compared_certs_occurrences.txt", "w", encoding="utf-8") as out:
    for idx, pos in enumerate(matches):
        start = max(0, pos - 100)
        end = min(len(content), pos + 300)
        out.write(f"Occurrence {idx+1}:\n{content[start:end]}\n")
        out.write("-" * 40 + "\n")

print("Saved to scratch/compared_certs_occurrences.txt")
