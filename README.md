# 🦉 NIGHTOWL - Premium T-Shirt Store

A full Django e-commerce website for the **NIGHTOWL** streetwear brand.

---

## 🚀 How to Run

### Step 1 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3 — Create Admin Superuser
```bash
python manage.py createsuperuser
```
Enter your username, email, and password when prompted.

### Step 4 — Start the Server
```bash
python manage.py runserver
```

Open your browser and go to: **http://127.0.0.1:8000**

---

## 🛠️ Admin Panel
Go to: **http://127.0.0.1:8000/admin/**

From the admin panel you can:
- ➕ Add T-shirt products with images, prices, sizes
- 📂 Create categories (e.g. Graphic Tees, Minimalist, Drop Collection)
- 📦 View and manage customer orders
- 🌟 Mark products as "Featured" to show on homepage

---

## 📁 Project Structure

```
NightOwl/
├── NightOwl/           → Project settings, urls, wsgi, asgi
├── AuthApp/            → Login, Signup, Logout
├── ShopApp/            → Products, Cart, Checkout, Orders
├── templates/          → All HTML pages
├── static/css/         → style.css (brand styling)
├── media/              → Uploaded product images
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🌟 Features
- 🔐 User authentication (signup/login/logout)
- 🛍️ Product listing with category filter & search
- 👕 Product detail with size selector & quantity
- 🛒 Shopping cart (add, remove items)
- 📦 Checkout with shipping details
- 📋 Order history for each user
- 🔧 Full admin panel to manage products & orders
- 🎨 Dark theme with NIGHTOWL branding

---

## 💡 Tips
- Add products via `/admin/` after logging in as superuser
- Upload product images for best look
- Mark your best products as "Featured" to show on homepage
- Categories help users filter products

---

*Built with Django 🐍 | NIGHTOWL © 2025*
