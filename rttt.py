import webbrowser
import os

def open_url_in_termux():
    # الرابط الذي تريد فتحه
    url = "https://www.example.com"  # ضع رابطك هنا
    
    print("جاري فتح الرابط...")
    print(f"الرابط: {url}")
    
    try:
        # محاولة فتح المتصفح الافتراضي في Termux
        webbrowser.open(url)
        print("تم فتح الرابط بنجاح!")
    except Exception as e:
        print(f"حدث خطأ: {e}")
        print("\nيمكنك فتح الرابط يدوياً عن طريق:")
        print(f"termux-open-url '{url}'")

if __name__ == "__main__":
    # التأكد من أننا في Termux
    if "com.termux" in os.environ.get('PREFIX', ''):
        open_url_in_termux()
    else:
        print("هذا الكود مصمم للتشغيل على Termux فقط.")
        response = input("هل تريد فتح الرابط على أي حال؟ (y/n): ")
        if response.lower() == 'y':
            open_url_in_termux()
