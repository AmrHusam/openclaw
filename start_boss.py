import sys
import os

# 1. تحديد المسار الكامل للمجلد الحالي
current_dir = os.path.dirname(os.path.abspath(__file__))
# 2. إضافة المجلد الحالي ومجلد openclaw الفرعي للمسارات
sys.path.append(current_dir)
sys.path.append(os.path.join(current_dir, "openclaw"))

print("--- جاري محاولة الربط بالقوة ---")

try:
    # محاولة الاستدعاء المباشر للملف (الذي يحتوي على كلاس Agent)
    from openclaw.core import Agent # جربنا core لأن معظم مشاريع openclaw تضع العميل هناك
    print("✅ تم العثور على العميل في مجلد core")
except ImportError:
    try:
        from openclaw import Agent
        print("✅ تم العثور على العميل في المجلد الرئيسي")
    except ImportError:
        print("❌ لم نجد مكتبة Agent.. تأكد من وجود ملف اسمه agent.py أو core.py داخل مجلد openclaw")
        sys.exit()

# تشغيل العقل
try:
    the_brain = Agent(skills_path="./skills")
    print("🚀 العقل يعمل الآن! بدأنا مراقبة الذهب...")
    while True:
        the_brain.run_all_skills()
except Exception as e:
    print(f"⚠️ خطأ في التشغيل: {e}")