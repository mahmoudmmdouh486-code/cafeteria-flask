from cafeteria_flask.app import app
from cafeteria_flask.models import db

with app.app_context():
    db.create_all()
    print('تم إنشاء الجداول بنجاح!')
