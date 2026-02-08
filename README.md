# 🍽️ EAT & BITE — Restaurant Website (Django Project)

### 🎓 Backend Web Development Project

A fully functional **restaurant management website** built using **Django 6**, featuring a searchable and categorized menu, dine-in reservations, and admin panel management.  
This project demonstrates backend development concepts including database models, forms, ORM, and dynamic page rendering.

---

## 🚀 Features

- 🏠 **Home Page:** Overview of the restaurant with category quick links  
- 🍔 **Menu Page:** Dynamic menu loaded from the database with search and category filter  
- 🕰️ **History Page:** Brief background of the restaurant  
- ☎️ **Contact Page:** Static contact details  
- 🍽️ **Dine-In Page:** Reservation form (saves to database)  
- ⚙️ **Admin Panel:** Add, update, and manage menu items and reservations  

---

## 🛠️ Tech Stack
------------------------------------------------
| Component   | Technology Used  |
|-------------------|-------------------------|
| Framework    | Django 6 		     |
| Language       | Python 3.x 	     |
| Database       |  SQLite         	     |
| Frontend        | HTML, CSS    	     |
| Admin Panel  | Django Admin      |
------------------------------------------------
---
## 📁 Folder Structure

EATnBITE/
├── eatandbite/
│ ├── settings.py
│ ├── urls.py
│
├── restaurant/
│ ├── admin.py
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ ├── sample_data.py
│ ├── templates/
│ │ ├── home.html
│ │ ├── menu.html
│ │ ├── history.html
│ │ ├── contact.html
│ │ └── dinein.html
│ ├── static/
│ │ └── style.css
│
├── db.sqlite3
├── manage.py
└── README.md


---

## ⚙️ Setup and Run Instructions

### 1️⃣ Install dependencies
Make sure Python is installed, then run:
```bash
pip install django

2️⃣ Run migrations
python manage.py makemigrations
python manage.py migrate

3️⃣ Create superuser (for admin)
python manage.py createsuperuser


Enter a username, email, and password when prompted.

4️⃣ Load sample data (menu + reservations)
python manage.py shell < restaurant/sample_data.py

5️⃣ Start development server
python manage.py runserver


Now open your browser and visit:
👉 http://127.0.0.1:8000/

🔐 Admin Panel

Visit the admin portal to manage menu and reservations:
👉 http://127.0.0.1:8000/admin/

Login using the superuser account you created.

🧾 Database Models
🍴 MenuItem
Field					   Type							     Description
name					CharField						       Dish name
description				TextField							Details about the dish
price					DecimalField						        Dish price
category					CharField						Starters / Main Course / Desserts / Drinks
is_available				BooleanField						         Availability flag
🍽️ Reservation
Field	Type	Description
name	CharField	Customer name
email	EmailField	Customer email
phone	CharField	Phone number
date 	DateField	Reservation date
time	TimeField	Reservation time
num_people	IntegerField	Number of people
🖼️ Screenshot Added

🏠 Home Page

🍔 Menu Page (showing all dishes)

🔍 Menu Page (after using search/filter)

🍽️ Dine-In Form

⚙️ Django Admin panel (showing menu and reservations)

🧠 Learning Outcomes

Implementing Django MVC (Model-View-Template) structure

Handling database models and migrations

Using Django ORM for dynamic data display

Creating and styling HTML templates

Developing backend logic for search and filters

🧾 Conclusion

The EAT & BITE project demonstrates key backend web development concepts using Django 6.
It successfully integrates database-driven functionality, a clean UI, and an administrative backend — ideal for a college-level backend project submission.