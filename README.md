# 🍱 GoodBites - Food Donation & Management Platform

## 📖 Description
GoodBites is a full-stack web application designed to reduce food waste by connecting restaurants, individuals, and organizations (old age homes/orphanages).

The platform allows users to donate excess food, view available food items, and place orders efficiently.

---

## 🚀 Features

### 👤 User & Organization Module
- Registration for restaurants and organizations
- Secure login system for both users

### 🍽️ Food Management
- Post food with details (type, quantity, expiry, image)
- View available food items
- Automatic removal of expired food

### 📦 Ordering System
- Order food items from available list
- View bookings and orders
- Cancel orders functionality

### 🎁 Donation Feature
- Customer food donation option
- Upload food images

### 🎨 UI Features
- Responsive design using HTML & CSS
- Clean navigation system
- Dynamic content rendering using Flask

---

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python (Flask)

### Database
- MySQL

---

## 📂 Project Structure
GoodBites/
│── app.py
│── templates/
│ ├── register.html
│ ├── login.html
│ ├── rest_login.html
│ ├── oldage_login.html
│ ├── rest_home.html
│ ├── orph_home.html
│ ├── postfood.html
│ ├── customer_donate.html
│ ├── available_food.html
│ ├── view_food.html
│ ├── view_orders.html
│ ├── view_bookings.html
│
│── static/
│ ├── css/
│ ├── images/
│
│── requirements.txt
│── README.md
