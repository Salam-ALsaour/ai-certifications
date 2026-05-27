import csv
import json
import re
import os

csv_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\certificate_links.csv"
html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

def main():
    print("Starting HTML dataset build...")
    
    # 1. Load CSV data into a lookup dictionary (case-insensitive keys)
    csv_db = {}
    if not os.path.exists(csv_path):
        print("Error: CSV file not found!")
        return
        
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row.get("certificate_name", "").strip()
            if name:
                csv_db[name.lower()] = {
                    "desc": row.get("description", "").strip(),
                    "courseUrl": row.get("course_url", "").strip(),
                    "examUrl": row.get("exam_url", "").strip()
                }
    
    print(f"Loaded {len(csv_db)} certificates from CSV database.")
    
    # 2. Load the existing HTML file
    if not os.path.exists(html_path):
        print("Error: HTML template not found!")
        return
        
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
        
    # 3. Locate the const DATA = [ ... ]; block in the HTML
    match = re.search(r"const DATA = \[\s*(.*?)\s*\];", html_content, re.DOTALL)
    if not match:
        print("Error: Could not locate the 'const DATA' block in the HTML file.")
        return
        
    js_block = "[" + match.group(1) + "]"
    try:
        data = json.loads(js_block)
    except Exception as e:
        print(f"Error: Failed to parse JS DATA block as JSON: {e}")
        return
        
    print(f"Extracted {len(data)} items from existing HTML dataset.")
    
    # 4. Enrich and update dataset
    updated_count = 0
    for item in data:
        name = item.get("n", "").strip()
        provider = item.get("p", "").strip()
        
        # Determine content classification (cert vs course)
        p_lower = provider.lower()
        n_lower = name.lower()
        is_course = False
        
        # Course provider patterns
        if "deeplearning" in p_lower or "stanford" in p_lower or "ibm" in p_lower or "vanderbilt" in p_lower or "simplilearn" in p_lower or "udacity" in p_lower or "coursera" in p_lower:
            is_course = True
            
        # Exception patterns that are actually certifications
        if "certified associate" in n_lower or "certified professional" in n_lower or "aigp" in n_lower or "certified ai" in n_lower or "quantum" in n_lower:
            is_course = False
            
        item["t"] = "course" if is_course else "cert"
        
        # Apply support policy alignment: courses are not supported by target funds
        if is_course:
            item["s"] = "غير مدعومة"
            
        # Update details from CSV if match exists
        if n_lower in csv_db:
            csv_item = csv_db[n_lower]
            if csv_item["desc"]:
                item["desc"] = csv_item["desc"]
            if csv_item["courseUrl"]:
                item["courseUrl"] = csv_item["courseUrl"]
            if csv_item["examUrl"]:
                item["examUrl"] = csv_item["examUrl"]
            updated_count += 1

    print(f"Successfully enriched/updated {updated_count} certificates matching CSV records.")
    
    # 5. Format updated DATA array to pretty JSON
    updated_data_json = json.dumps(data, ensure_ascii=False, indent=2)
    # Match the indentation style and format of const DATA
    formatted_data_js = f"const DATA = {updated_data_json};"
    
    # 6. Re-insert the updated const DATA block into HTML
    full_match = re.search(r"const DATA = \[\s*.*?\s*\];", html_content, re.DOTALL)
    if full_match:
        html_content = html_content[:full_match.start()] + formatted_data_js + html_content[full_match.end():]
        
        # Save updated HTML file
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        print("Compilation successful! Updated dataset compiled directly into HTML.")
    else:
        print("Error: Could not re-insert the updated DATA block into the HTML.")

if __name__ == "__main__":
    main()
