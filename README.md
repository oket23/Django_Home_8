# Sales CRM & World Info Dashboard

Full-stack Django web app for managing sales operations, inventory, and generating analytics reports.

### Features

* **Auth System:** Login required for CRUD operations to protect sensitive data.
* **CRM Module:** Full CRUD operations for Buyers, Sellers, Products, and Sales via Class-Based Views.
* **Advanced Analytics:** Real-time reporting using Django ORM (Aggregation & Annotation).
* **Dynamic Filtering:** Filter sales and performance by date ranges, specific sellers, or products.
* **World Info Module:** Tracking and filtering countries, regions, and languages.
* **Fully responsive:** Built with Bootstrap and Django Templates.

### Stack

* **Backend:** Python 3 + Django + SQLite (Dev) / PostgreSQL (Prod)
* **Frontend:** Django Templates + HTML5 + CSS3 + Bootstrap
* **Data Processing:** Django ORM + Requests (for external APIs)

### Quick Start

1. **Clone & Setup Environment**
```bash
git clone <your-repo-url>
cd django_home_8
python -m venv venv

```

2. **Activate Virtual Environment**

* Windows: `venv\Scripts\activate`
* macOS/Linux: `source venv/bin/activate`

3. **Install Dependencies & Run**

```bash
pip install django requests
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

```

Open `http://127.0.0.1:8000/crm/reports/` in your browser.

### Production

* **Database:** Switch from SQLite to PostgreSQL in `settings.py`.
* **Static Files:** Run `python manage.py collectstatic` and use WhiteNoise or Nginx to serve them.
* **Server:** Use Gunicorn or uWSGI to run the Django application.
* **Security:** Set `DEBUG = False` and configure `ALLOWED_HOSTS` in `settings.py`.
