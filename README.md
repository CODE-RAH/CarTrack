<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=240&color=0:1b5e20,100:0f172a&text=CarTrack&fontColor=ffffff&fontSize=65&fontAlignY=40&desc=Real-Time%20Car%20Detection%20with%20YOLOv8%20%26amp;%20OpenCV%20%7C%20CODE%20RAH&descAlignY=63&animation=twinkling" width="100%" />

# 🚗 تشخیص بلادرنگ خودرو با YOLOv8

### توسعه داده شده توسط تیم تخصصی CODE RAH 💻

</div>

---

## 🛑 بیانیه کپی‌رایت و مالکیت معنوی (مهم)

> ⚠️ **تذکر جدی برای همکاران و اساتید:**  
> این کد برای اولین بار در سطح اینترنت منتشر می‌شود و توسط **امیرفرخانی موسس آکادمی آنلاین کدراه** پیاده‌سازی و کدنویسی شده است.  
> هرگونه استفاده، برداشته شدن سورس‌کد، تولید محتوای ویدیویی مشابه در سطح وب و آموزش آن **منحصراً مشروط به ذکر منبع و نام CODE RAH** است.  
> در غیر این صورت هیچ‌گونه رضایتی وجود نداشته و عواقب آن متوجه فرد خاطی خواهد بود.

---

## 📝 درباره پروژه

**CarTrack** یک سیستم تشخیص بلادرنگ خودرو است که با استفاده از مدل **YOLOv8** و کتابخانه **OpenCV**، خودروها را در ویدیو شناسایی کرده و با کادر سبز علامت‌گذاری می‌کند. این پروژه پایه‌ای مناسب برای سیستم‌های نظارت ترافیکی، پارکینگ هوشمند و پردازش تصویر خودرویی است.

---

## ⚡ ویژگی‌ها

- 🎯 **تشخیص دقیق خودرو** — با مدل YOLOv8n بهینه‌شده
- 📹 **پردازش ویدیوی بلادرنگ** — فریم به فریم با OpenCV
- 🟩 **رسم کادر** — Bounding Box سبز دور هر خودرو
- 🏷️ **برچسب‌گذاری** — نمایش لیبل `car` روی هر تشخیص
- ⌨️ **خروج سریع** — با فشردن کلید `Q`
- 🪶 **سبک و سریع** — مدل `yolov8n` (Nano) برای اجرای روان

---

## 🚀 راهنمای نصب و اجرا

### 📥 مرحله اول: دانلود پروژه

روی دکمه سبز **Code** کلیک و **Download ZIP** را انتخاب کنید.

---

### 🧩 مرحله دوم: نصب Python

آخرین نسخه Python را نصب کرده و این گزینه را فعال کنید:
```text
Add Python to PATH

```

### 📦 مرحله سوم: نصب پکیج‌ها

pip install ultralytics opencv-python

> مدل `yolov8n.pt` در اولین اجرا به‌صورت خودکار دانلود می‌شود.

---

### 🎬 مرحله چهارم: آماده‌سازی ویدیو

فایل ویدیوی خود را در کنار فایل `main.py` قرار دهید و نام آن را در کد تنظیم کنید:


b = cv2.VideoCapture("your_video.mp4")

---

### ▶️ مرحله پنجم: اجرا


python main.py

---

## 📂 ساختار پروژه


CarTrack/
├── main.py
├── yolov8n.pt          ← (در اولین اجرا دانلود می‌شود)
└── c4.mp4              ← (ویدیوی ورودی شما)

---

## 🖥️ نحوه کار

| مرحله | توضیح |
|-------|-------|
| بارگذاری مدل | `YOLOv8n` برای تشخیص اشیاء |
| خواندن ویدیو | فریم به فریم با `VideoCapture` |
| تشخیص خودرو | فیلتر کلاس `car` از خروجی YOLO |
| رسم کادر | `cv2.rectangle` با رنگ سبز |
| نمایش لیبل | `cv2.putText` بالای کادر |
| خروج | فشردن کلید `Q` |

---

## ⚙️ پارامترهای قابل تنظیم

python
# تغییر مدل برای دقت بیشتر
a = YOLO('yolov8s.pt')   # Small
a = YOLO('yolov8m.pt')   # Medium
a = YOLO('yolov8l.pt')   # Large

# تغییر منبع ویدیو به وب‌کم
b = cv2.VideoCapture(0)

---

## 💡 نمونه خروجی


0: 480x640 3 cars, 12.4ms
Speed: 2.1ms preprocess, 12.4ms inference, 1.8ms postprocess

> روی هر خودرو یک کادر سبز با برچسب `car` نمایش داده می‌شود.

---

## ⚡ فناوری‌های استفاده‌شده

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-FF6B35?style=for-the-badge)
![Deep Learning](https://img.shields.io/badge/Deep%20Learning-Object%20Detection-00BCD4?style=for-the-badge)

</div>

---

## 🧠 درباره تیم CODE RAH

تیم **CODE RAH** یک گروه تخصصی در حوزه‌های پیشرفته فناوری است:

- 🤖 هوش مصنوعی و بینایی ماشین — `OpenCV` `YOLO` `ML`
- 💻 برنامه‌نویسی — `Python` `C#` `Java` `JavaScript`
- 🔒 امنیت سایبری — `Ethical Hacking` `Kali Linux`
- ⚙️ اینترنت اشیاء — `Arduino` `Raspberry Pi`

---

<div align="center">

## 💻 CODE RAH

### کدنویسی فقط نوشتن برنامه نیست؛ ساختن آینده است.

⭐ اگر از این پروژه خوشتان آمد، ستاره فراموش نشه ⭐

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&height=120&color=0:0f172a,100:1b5e20&section=footer" width="100%" />
`
