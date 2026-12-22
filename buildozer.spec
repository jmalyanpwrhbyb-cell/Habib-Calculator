[app]
# نام اپلیکیشن تو
title = Habib Calculator

# نام پکیج (بدون فاصله و حروف بزرگ)
package.name = habibcalc
package.domain = org.habib

# مسیر فایل‌های تو (چون main.py در پوشه اصلی است)
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# نسخه اپلیکیشن
version = 0.1

# نیازمندی‌ها (بسیار مهم برای اپلیکیشن تو)
requirements = python3,kivy,openssl

# تنظیمات نمایش (عمودی)
orientation = portrait

# اجازه دسترسی به اینترنت و لایسنس اندروید
android.accept_sdk_license = True
android.api = 33
android.minapi = 21
android.ndk = 25b

# این خط باعث می‌شود Buildozer بیشتر تلاش کند تا ابزارها را درست پیدا کند
android.skip_update = False

# تنظیمات برای اجرا در حالت تست
osx.python_version = 3
osx.kivy_version = 2.1.0

