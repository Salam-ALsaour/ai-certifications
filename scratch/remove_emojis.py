html_path = r"c:\Users\salam\OneDrive\سطح المكتب\Git_Hub_Repos\AI Professional Certificates\شهادات_الذكاء_الاصطناعي (1).html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace emoji lines
old_cert = "🏆 الشهادات المهنية الاحترافية (اختبار)"
new_cert = "الشهادات المهنية الاحترافية (اختبار)"

old_course = "📚 الكورسات التدريبية المقترحة (إتمام)"
new_course = "الكورسات التدريبية المقترحة (إتمام)"

replaced = False
if old_cert in content:
    content = content.replace(old_cert, new_cert)
    print("Replaced cert emoji.")
    replaced = True

if old_course in content:
    content = content.replace(old_course, new_course)
    print("Replaced course emoji.")
    replaced = True

if replaced:
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Saved HTML file successfully.")
else:
    print("Emojis not found in the expected format.")
