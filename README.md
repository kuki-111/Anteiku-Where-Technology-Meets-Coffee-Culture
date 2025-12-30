# Anteiku-Where-Technology-Meets-Coffee-Culture
# ☕ Anteiku - Coffee Ordering Website

A full-featured coffee ordering web application built with Django. Users can browse coffee products, add items to cart, place orders, and manage their account.

![Django](https://img.shields.io/badge/Django-5.0-green)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🎯 Features

- **User Authentication**: Register, login, and logout functionality
- **Product Management**: Browse and search coffee products
- **Shopping Cart**: Add, update, and remove items from cart
- **Order System**: Place orders and view order history
- **Admin Panel**: Full-featured admin interface for managing products, orders, and users
- **Image Upload**: Upload and display coffee product images
- **Dynamic Pricing**: Admin can update product prices anytime
- **Search & Filter**: Search by name and filter by category
- **Responsive Design**: Works on desktop, tablet, and mobile

## 🛠️ Technologies Used

- **Backend**: Django 5.0+
- **Database**: SQLite (development)
- **Frontend**: HTML5, CSS3, JavaScript
- **Image Processing**: Pillow
- **Authentication**: Django built-in authentication system

## 📋 Prerequisites

Before running this project, make sure you have:

- Python 3.10 or higher
- pip (Python package installer)
- Git

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/anteiku.git
cd anteiku
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django pillow
```

Or use requirements.txt (if available):
```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create admin credentials.

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

## 📱 Usage

### User Features

1. **Register**: Create a new account at `/register/`
2. **Login**: Login with credentials at `/login/`
3. **Browse**: View all available coffee products on homepage
4. **Search**: Use search bar to find specific products
5. **Add to Cart**: Click "Add to Cart" on any product
6. **Checkout**: Review cart and place order
7. **Order History**: View past orders at `/orders/`

### Admin Features

1. **Access Admin Panel**: Visit `http://127.0.0.1:8000/admin/`
2. **Manage Products**: Add, edit, or delete coffee products
3. **Upload Images**: Add product images through admin panel
4. **Update Prices**: Change product prices anytime
5. **Manage Orders**: View and update order status
6. **User Management**: View and manage user accounts

## 📁 Project Structure

```
Anteiku/
├── anteiku_project/        # Project settings
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── cafe/                   # Main application
│   ├── migrations/        # Database migrations
│   ├── templates/         # HTML templates
│   │   └── cafe/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── cart.html
│   │       ├── coffee_detail.html
│   │       └── order_history.html
│   ├── admin.py           # Admin configuration
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   └── urls.py            # App URL configuration
├── media/                  # User uploaded files
│   └── coffee_images/     # Coffee product images
├── .gitignore             # Git ignore file
├── manage.py              # Django management script
└── README.md              # This file
```

## 🗄️ Database Models

### Coffee
- Name, description, price
- Category (hot, cold, espresso, specialty)
- Image
- Availability status

### Cart
- User reference
- Coffee product reference
- Quantity

### Order
- User reference
- Total amount
- Status (pending, processing, completed, cancelled)
- Timestamps

### OrderItem
- Order reference
- Coffee product reference
- Quantity and price

## 🎨 Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Admin Panel
![Admin Panel](screenshots/admin.png)

### Shopping Cart
![Cart](screenshots/cart.png)

## 🔒 Security Features

- CSRF protection enabled
- Password hashing with Django's built-in system
- Login required for cart and checkout
- User-specific cart and order isolation

## 🚀 Deployment

For production deployment:

1. Update `settings.py`:
   - Set `DEBUG = False`
   - Update `ALLOWED_HOSTS`
   - Configure static files
   
2. Use PostgreSQL instead of SQLite
3. Set up environment variables for sensitive data
4. Use gunicorn as WSGI server
5. Configure nginx as reverse proxy

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap Icons
- Coffee images from Unsplash

## 📞 Support

If you have any questions or issues, please open an issue on GitHub.

---

Made with ❤️ and ☕ by [Your Name]
