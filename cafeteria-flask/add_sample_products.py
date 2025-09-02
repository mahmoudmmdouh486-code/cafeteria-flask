#!/usr/bin/env python3
"""
سكريبت لإضافة منتجات عينة إلى قاعدة البيانات
"""

import sys
import os

# إضافة مسار المشروع إلى sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from models import Product

def add_sample_products():
    """إضافة منتجات عينة إلى قاعدة البيانات"""

    # قائمة المنتجات العينة
    sample_products = [
        # الطعام
        {
            'name': 'شاورما دجاج',
            'price': 25.0,
            'category': 'Food',
            'image': '/static/images/shawarma.jpg'
        },
        {
            'name': 'بيتزا مارغريتا',
            'price': 35.0,
            'category': 'Food',
            'image': '/static/images/pizza.jpg'
        },
        {
            'name': 'برغر كلاسيكي',
            'price': 30.0,
            'category': 'Food',
            'image': '/static/images/burger.jpg'
        },
        {
            'name': 'كريب Nutella',
            'price': 20.0,
            'category': 'Food',
            'image': '/static/images/crepe.jpg'
        },
        {
            'name': 'سلطة سيزر',
            'price': 22.0,
            'category': 'Food',
            'image': '/static/images/salad.jpg'
        },
        {
            'name': 'ساندويتش تونة',
            'price': 18.0,
            'category': 'Food',
            'image': '/static/images/tuna_sandwich.jpg'
        },
        {
            'name': 'فاهيتا دجاج',
            'price': 28.0,
            'category': 'Food',
            'image': '/static/images/fajita.jpg'
        },
        {
            'name': 'باستا كربونارا',
            'price': 32.0,
            'category': 'Food',
            'image': '/static/images/pasta.jpg'
        },

        # المشروبات
        {
            'name': 'قهوة تركية',
            'price': 8.0,
            'category': 'Drink',
            'image': '/static/images/turkish_coffee.jpg'
        },
        {
            'name': 'عصير برتقال طازج',
            'price': 12.0,
            'category': 'Drink',
            'image': '/static/images/orange_juice.jpg'
        },
        {
            'name': 'شاي أخضر',
            'price': 6.0,
            'category': 'Drink',
            'image': '/static/images/green_tea.jpg'
        },
        {
            'name': 'موكا لاتيه',
            'price': 15.0,
            'category': 'Drink',
            'image': '/static/images/mocha_latte.jpg'
        },
        {
            'name': 'عصير مانجو',
            'price': 14.0,
            'category': 'Drink',
            'image': '/static/images/mango_juice.jpg'
        },
        {
            'name': 'كابتشينو',
            'price': 13.0,
            'category': 'Drink',
            'image': '/static/images/cappuccino.jpg'
        },
        {
            'name': 'ميلك شيك فراولة',
            'price': 16.0,
            'category': 'Drink',
            'image': '/static/images/strawberry_milkshake.jpg'
        },
        {
            'name': 'ماء معدني',
            'price': 3.0,
            'category': 'Drink',
            'image': '/static/images/mineral_water.jpg'
        },
        {
            'name': 'قهوة أمريكانو',
            'price': 10.0,
            'category': 'Drink',
            'image': '/static/images/americano.jpg'
        },
        {
            'name': 'عصير أناناس',
            'price': 13.0,
            'category': 'Drink',
            'image': '/static/images/pineapple_juice.jpg'
        }
    ]

    try:
        with app.app_context():
            # التحقق من وجود المنتجات مسبقاً
            existing_products = Product.query.count()
            if existing_products > 0:
                print(f"⚠️  يوجد {existing_products} منتج موجود مسبقاً في قاعدة البيانات")
                response = input("هل تريد حذف المنتجات الموجودة وإضافة المنتجات الجديدة؟ (y/n): ")
                if response.lower() == 'y':
                    Product.query.delete()
                    db.session.commit()
                    print("✅ تم حذف المنتجات الموجودة")
                else:
                    print("ℹ️  تم إلغاء العملية")
                    return

            # إضافة المنتجات الجديدة
            added_count = 0
            for product_data in sample_products:
                # التحقق من عدم وجود المنتج مسبقاً
                existing = Product.query.filter_by(name=product_data['name']).first()
                if not existing:
                    product = Product(
                        name=product_data['name'],
                        price=product_data['price'],
                        category=product_data['category'],
                        image=product_data['image']
                    )
                    db.session.add(product)
                    added_count += 1
                    print(f"➕ تم إضافة: {product_data['name']}")
                else:
                    print(f"⚠️  المنتج موجود مسبقاً: {product_data['name']}")

            db.session.commit()
            print(f"\n🎉 تم إضافة {added_count} منتج جديد بنجاح!")
            print("📊 إحصائيات المنتجات:")
            food_count = Product.query.filter_by(category='Food').count()
            drink_count = Product.query.filter_by(category='Drink').count()
            print(f"🍽️  الطعام: {food_count} منتج")
            print(f"🥤 المشروبات: {drink_count} منتج")
            print(f"📦 المجموع: {food_count + drink_count} منتج")

    except Exception as e:
        print(f"❌ خطأ في إضافة المنتجات: {str(e)}")
        db.session.rollback()

if __name__ == "__main__":
    print("🚀 بدء إضافة المنتجات العينة...")
    add_sample_products()
    print("✅ انتهت العملية!")
