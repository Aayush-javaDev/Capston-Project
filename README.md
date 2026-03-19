# 🍋 Little Lemon Restaurant API

## 📌 Project Overview
This is a Django REST Framework based backend project for managing restaurant menu and bookings. It provides secure REST APIs with authentication and supports CRUD operations.

---

## 🚀 Features
- View menu items
- Add, update, delete menu items
- Booking system
- Token-based authentication
- RESTful API using ViewSets
- Browsable API interface

---

## 🛠️ Tech Stack
- Python
- Django
- Django REST Framework
- MySQL
- Djoser (Authentication)

---

## 📂 Project Structure
littlelemon_project/
├── LittleLemon/
├── reastaurant/
├── manage.py
├── README.md

## ⚙️ Installation & Setup

### 1. Clone repository
```bash
git clone <your-repo-link>
cd littlelemon_project

## ⚙️ Installation & Setup

### 1. Clone repository
```bash
git clone <your-repo-link>
cd littlelemon_project
2. Create virtual environment
python -m venv venv
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Configure database (MySQL)

Update settings.py with your DB credentials.

5. Run migrations
python manage.py migrate
6. Create superuser
python manage.py createsuperuser
7. Run server
python manage.py runserver
🔐 Authentication

Get token:

POST /api-token-auth/

Use token in headers:

Authorization: Token <your_token>
📡 API Endpoints
Method	Endpoint	Description
GET	    /menu/	    List menu items
POST	/menu/	    Add menu item
GET	    /booking/	List bookings
POST	/booking/	Create booking