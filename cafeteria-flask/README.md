# نظام إدارة الكافيتريا

نظام إدارة شامل للكافيتريا مبني باستخدام Flask و PostgreSQL.

## المتطلبات

- Python 3.8 أو أحدث
- قاعدة بيانات PostgreSQL
- pip لإدارة الحزم

## التثبيت

### 1. تثبيت المتطلبات
```bash
cd cafeteria-flask
pip install -r requirements.txt
```

### 2. إعداد قاعدة البيانات
- تأكد من وجود قاعدة بيانات PostgreSQL بالاسم `cafeteria_db`
- تأكد من صحة بيانات الدخول في ملف `app.py`

### 3. تهيئة قاعدة البيانات
```bash
python init_db.py
```

### 4. تشغيل النظام
```bash
python run.py
```

النظام سيعمل على: http://localhost:5000

## الميزات الرئيسية

- إدارة المستخدمين (تسجيل وتسجيل دخول)
- عرض قائمة المنتجات
- نظام طلب المنتجات
- لوحة تحكم للمشرفين
- إدارة المنتجات والطلبات

## هيكل المشروع

```
cafeteria-flask/
├── app.py              # التطبيق الرئيسي
├── models.py           # نماذج قاعدة البيانات
├── routes.py           # المسارات والوظائف
├── run.py              # ملف تشغيل التطبيق
├── requirements.txt    # المتطلبات
├── static/             # الملفات الثابتة (CSS, JS, صور)
└── templates/          # قوالب HTML
    ├── base.html
    ├── home.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    ├── order.html
    ├── admin_products.html
    ├── admin_orders.html
    ├── add_product.html
    └── edit_product.html
```

## استكشاف الأخطاء

إذا واجهت مشاكل:
1. تأكد من تثبيت جميع المتطلبات
2. تحقق من إعدادات قاعدة البيانات PostgreSQL
3. تأكد من وجود جميع ملفات القوالب
