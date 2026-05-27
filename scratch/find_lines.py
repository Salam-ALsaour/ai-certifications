import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

def find_in_file(filepath, query):
    print(f"\n--- Searching for '{query}' in {filepath} ---")
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for idx, line in enumerate(f, 1):
                if query.lower() in line.lower():
                    print(f"Line {idx}: {line.strip()[:120]}")
    except Exception as e:
        print(f"Error reading {filepath}: {e}")

if __name__ == '__main__':
    query = sys.argv[1] if len(sys.argv) > 1 else "roadmap"
    f1 = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\scratch\build_html.py"
    f2 = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"
    find_in_file(f1, query)
    find_in_file(f2, query)
