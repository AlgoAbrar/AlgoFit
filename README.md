# 🏋️ AlgoFit - Gym Management REST API with Django DRF

**AlgoFit** is a scalable and modular Gym Management backend API built using **Django** and **Django REST Framework**. It supports full **user authentication**, **role-based access control**, **membership management**, **fitness class scheduling**, **attendance tracking**, **payments**, **feedback**, and **reports/analytics**. Designed with RESTful principles, JWT authentication, and interactive API documentation, it’s suitable for real-world use cases and CV/portfolio demonstration.

---

## 🚀 Overview

AlgoFit enables the following capabilities:

- Users can register, log in, and authenticate using **JWT tokens**.
- Admins can manage all users, memberships, classes, payments, and reports.
- Staff can manage classes, mark attendance, and view members.
- Members can view and book classes, manage subscriptions, make payments, and leave feedback.
- All APIs are documented using **Swagger** and **ReDoc** interfaces.

---

## ✨ Core Features

| Category                     | Description                                                         |
| ---------------------------- | ------------------------------------------------------------------- |
| 👤 **User Authentication**   | Registration, login, logout, email verification, JWT authentication |
| 🏋️ **Fitness Classes**       | CRUD operations for classes, booking system, class schedules        |
| 💳 **Membership & Payments** | Subscription plans, payment management, payment history             |
| 📊 **Attendance Tracking**   | Staff can mark attendance; members and admin can view reports       |
| 📝 **Feedback & Reviews**    | Members can leave feedback; staff and admin can view feedback       |
| 📈 **Reports & Analytics**   | Admin can generate membership, attendance, and feedback reports     |
| 📚 **API Documentation**     | Swagger UI and ReDoc via **drf-yasg**                               |

---

## 🧰 Tech Stack

| Technology                      | Purpose                              |
| ------------------------------- | ------------------------------------ |
| **Django**                      | Core web framework                   |
| **Django REST Framework (DRF)** | REST API development                 |
| **Djoser**                      | User authentication & management     |
| **SimpleJWT**                   | JWT-based authentication             |
| **drf-yasg**                    | Swagger and ReDoc documentation      |
| **SQLite**                      | Lightweight database for development |
| **PostgreSQL**                  | Production-ready relational database |
| **python-decouple**             | Environment variable management      |

---

## 🛠️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/algoabrar/algo_fit.git
cd algo_fit
```

### 2. Create & activate virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create superuser

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Visit: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 🧾 API Documentation

| Tool    | URL                                                              |
| ------- | ---------------------------------------------------------------- |
| Swagger | [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/) |
| ReDoc   | [http://127.0.0.1:8000/redoc/](http://127.0.0.1:8000/redoc/)     |

---

## 🔐 Authentication

AlgoFit uses **JWT** authentication via **Djoser** and **SimpleJWT**.

### Common Endpoints:

| Method | Endpoint               | Description                    |
| ------ | ---------------------- | ------------------------------ |
| POST   | `/api/users/register/` | Register a new user            |
| POST   | `/api/jwt/create/`     | Obtain access & refresh tokens |
| POST   | `/api/jwt/refresh/`    | Refresh access token           |
| POST   | `/api/jwt/verify/`     | Verify token validity          |

> All protected endpoints require the header: `Authorization: JWT <your_token>`

---

## 🔧 Environment Variables

Create a `.env` file:

```ini
SECRET_KEY=your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@example.com
EMAIL_HOST_PASSWORD=your_email_password
EMAIL_USE_TLS=True
```

---

## ✅ Future Enhancements

- Payment gateway integration (Stripe/PayPal)
- Frontend integration (React/Vue)
- PDF/CSV report exports
- Advanced analytics dashboard

---

## 📜 License

This project is licensed under the **MIT License**.
See the [LICENSE](LICENSE) file for full details.

---

## 👤 Author

Made with ❤️ by **[Saiyedul Abrar](https://github.com/algoabrar)**

For collaboration or feedback, connect via GitHub.
