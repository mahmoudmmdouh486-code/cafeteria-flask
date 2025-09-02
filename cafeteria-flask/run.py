#!/usr/bin/env python3
"""
ملف تشغيل تطبيق الكافيتريا
"""

from app import app

if __name__ == '__main__':
    print("جاري تشغيل تطبيق الكافيتريا...")
    print("يمكنك الوصول للتطبيق على: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
