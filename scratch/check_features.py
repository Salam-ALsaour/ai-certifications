html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

features = {
    "Content Classification CSS": ".class-badge",
    "Content Classification Sidebar Filter": "تصنيف المحتوى",
    "Classification Badge JS Function": "getClassificationBadgeHTML",
    "Table Header 'اسم المرجع'": "اسم المرجع",
    "Table Header 'التصنيف'": "التصنيف",
    "Card Classification Badge": "getClassificationBadgeHTML(cert.t)",
    "Course-specific comparison links": "الكورس (كورسيرا)",
    "Course-specific modal action buttons": "الذهاب للكورس (كورسيرا)",
    "Course-specific timeline buttons": "رابط الكورس (كورسيرا)"
}

with open("scratch/feature_check.txt", "w", encoding="utf-8") as out:
    out.write("Checking features inside HTML...\n")
    for name, query in features.items():
        found = query in content
        out.write(f"{name} ('{query}'): {'FOUND' if found else 'NOT FOUND'}\n")

print("Saved feature check results to scratch/feature_check.txt")
