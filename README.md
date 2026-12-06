# AKCart – Django E-Commerce Platform

**AKCart** is a Django-based e-commerce web application designed to provide an organized online shopping experience. The project follows a modular architecture, separating customer management, product management, orders, and payment functionality into dedicated Django applications.

## Project Overview

AKCart is developed using Python and Django, with a structured backend architecture for managing essential e-commerce operations.

## Features

- Product management
- Customer management
- Order management
- Payment module
- Media and static file management
- Template-based frontend
- Modular Django application structure
- SQLite database integration

## Technology Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite3
- **Development Tools:** VS Code, Git, GitHub

## Project Structure

```text
AKCart/
│
├── akcart/          # Main Django application
├── customers/       # Customer management
├── media/           # Uploaded media files
├── orders/          # Order management
├── payment/         # Payment functionality
├── products/        # Product management
├── static/          # Static assets
├── templates/       # HTML templates
├── themes/          # Theme-related resources
│
├── db.sqlite3       # SQLite database
├── manage.py        # Django management script
└── .gitignore       # Git ignore configuration
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ansarkp100/AKCart.git
```

### 2. Navigate to the Project

```bash
cd AKCart
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install django
```

Install any additional packages required by the project.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

## Database

The project uses SQLite3 as its database.

Database migrations are managed through Django's migration system.

## Development

This project is structured using Django applications to keep different functionalities organized and maintainable.

## Author

**K ANSAR**

- GitHub: [ansarkp100](https://github.com/ansarkp100)
- Portfolio: https://ansarkp10.github.io/
- Projects Portfolio: https://akprojecthub.github.io/

---

**AKCart – Django E-Commerce Project**

