# Murad Buildings - Tender va Procurement tizimi

## Loyiha haqida

"Murad Buildings" qurilish kompaniyasi uchun yaratilgan to'liq funksional Tender va Xarid boshqaruvi tizimi.

## Asosiy xususiyatlar

### 🔐 Foydalanuvchilar boshqaruvi
- Custom User modeli
- Rollar: Admin, Manager, Xarid bo'limi, Yetkazib beruvchi
- Ro'yxatdan o'tish, kirish, chiqish
- Profil boshqaruvi

### 📊 Dashboard (har bir rol uchun)
- **Admin/Manager**: Umumiy statistika, tenderlar, takliflar
- **Xarid bo'limi**: Mening xarid so'rovlari
- **Yetkazib beruvchi**: Mening takliflarim, ochiq tenderlar

### 🏗️ Tender boshqaruvi
- Tender yaratish, tahrirlash, e'lon qilish, yopish
- Tender turlari: Bino qurilishi, Ta'mirlash, Infratuzilma, Boshqa
- Fayl yuklash (tender hujjatlari)
- Qidiruv va filtr
- Tender holatlari: Qoralama, E'lon qilingan, Yopilgan, G'olib chiqarilgan

### 💰 Taklif berish tizimi
- Yetkazib beruvchilar ochiq tenderlarga taklif yuborishi
- Taklif maydonlari: Narx, yetkazib berish muddati, izoh
- Taklif holatlari: Ko'rib chiqilmoqda, Qabul qilingan, Rad etilgan
- Manager taklifni ko'rib chiqib, g'olibni belgilashi

### 🛒 Xarid boshqaruvi
- Xarid so'rovi (RFQ) yaratish
- Materiallar ro'yxati
- Xarid buyurtmasi (Purchase Order) yaratish

### 👥 Yetkazib beruvchilar moduli
- Yetkazib beruvchi profili (kompaniya nomi, kontakt, STIR, reyting)
- Yetkazib beruvchi ro'yxatdan o'tishi va admin tomonidan tasdiqlanishi
- Reyting tizimi

### 🔔 Qo'shimcha xususiyatlar
- Faoliyat logi (kim, qachon, nima qilgan)
- Ichki bildirishnomalar
- Responsive dizayn (Bootstrap 5)
- To'liq o'zbek tili

## Texnologiyalar

- **Backend**: Django 5.1.4
- **Frontend**: Bootstrap 5.3, Font Awesome
- **Database**: SQLite3
- **Language**: Python 3.8+
- **Localization**: O'zbek tili (uz)

## O'rnatish

### 1. Kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 2. Migratsiyalarni qo'llash
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Superuser yaratish
```bash
python manage.py createsuperuser
```

### 4. Serverni ishga tushirish
```bash
python manage.py runserver
```

## Loyiha tuzilishi

```
murad-buildings-tender-procurement/
├── manage.py
├── murad_tender/          # project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/              # Foydalanuvchilar
│   ├── models.py          # User, UserProfile
│   ├── views.py           # login, signup, profile
│   ├── forms.py           # CustomUserCreationForm
│   └── urls.py
├── tenders/               # Tenderlar
│   ├── models.py          # Tender, TenderDocument, Bid, BidDocument
│   ├── views.py           # tender CRUD, bid CRUD
│   ├── forms.py           # TenderForm, BidForm
│   └── urls.py
├── procurement/           # Xaridlar
│   ├── models.py          # ProcurementRequest, ProcurementItem, PurchaseOrder
│   ├── views.py           # procurement CRUD
│   ├── forms.py           # ProcurementRequestForm
│   └── urls.py
├── suppliers/             # Yetkazib beruvchilar
│   ├── models.py          # Supplier, SupplierDocument, SupplierRating
│   ├── views.py           # supplier list, detail
│   └── urls.py
├── core/                  # Asosiy modul
│   ├── models.py          # ActivityLog, Notification, SystemSetting
│   ├── views.py           # dashboard, notifications
│   └── urls.py
├── templates/             # HTML shablonlar
│   ├── base.html
│   ├── accounts/
│   ├── dashboard/
│   ├── tenders/
│   └── bids/
├── static/                # CSS, JS, rasmlar
├── media/                 # Yuklangan fayllar
├── requirements.txt
└── README.md
```

## Foydalanish

### Admin/Manager uchun
1. Tizimga kiring (admin/manager rolida)
2. Tender yarating va e'lon qiling
3. Takliflarni ko'rib chiqing
4. G'olibni belgilang

### Xarid bo'limi uchun
1. Tizimga kiring (procurement_officer rolida)
2. Xarid so'rovlarini yarating
3. Tenderlarni kuzating

### Yetkazib beruvchi uchun
1. Ro'yxatdan o'ting (supplier rolida)
2. Ochiq tenderlarni ko'ring
3. Takliflar yuboring
4. Natijalarni kuzating

## Sozlamalar

### Til va vaqt zonasi
```python
# settings.py
LANGUAGE_CODE = 'uz'
TIME_ZONE = 'Asia/Tashkent'
USE_I18N = True
USE_L10N = True
```

### Media fayllari
```python
# settings.py
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

## Qo'shimcha ma'lumot

- Barcha interfeys o'zbek tilida
- Responsive dizayn (mobil qurilmalar uchun mos)
- Bootstrap 5 + Murad Buildings uslubi (ko'k va oltin ranglar)
- Xavfsizlik (CSRF, XSS himoyasi)
- Faoliyat logi
- Bildirishnomalar tizimi

## Muallif

Loyiha Django 5.1+ da to'liq ishlaydigan qilib yaratilgan.
Barcha kodlar toza, o'qilishi oson va kengaytirishga qulay.

## Litsenziya

© 2024 Murad Buildings. Barcha huquqlar himoyalangan.
