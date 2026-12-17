# Django CRUD (Mahsulotlar)

## Ishga tushirish
```
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations products
python manage.py migrate
python manage.py createsuperuser   # ixtiyoriy (admin uchun)
python manage.py runserver
```
Brauzerda: http://127.0.0.1:8000/  |  Admin: http://127.0.0.1:8000/admin/

## URL'lar
- `/` — ro'yxat (qidiruv + sahifalash)
- `/product/add/` — yaratish
- `/product/<id>/` — ko'rish
- `/product/<id>/edit/` — tahrirlash
- `/product/<id>/delete/` — o'chirish

Testlar: `python manage.py test`
