# inventory api
## Project Overview
The Inventory Management API is a backend system built with Django and Django REST Framework that allows businesses to manage products, track stock levels, and handle inventory records through RESTful APIs.
## Features
- Create, update, delete, and retrieve products
- Track product inventory and stock levels
- RESTful API endpoints
- Admin interface for management
- Modular Django app structure
## Technologies Used
- Python
- Django
- Django REST Framework
- SQLite
- Git
## Installation
1. Clone the repository
```bash
git https://github.com/Selamawitzmariyam/inventory_api.git
```
2. Navigate to the project folder
```Bash
cd inventory_api
```
3. Create virtual environment
```bash
python -m venv venv
```
4. Activate environment
**Windows CMD:**
```bash
venv\Scripts\activate
```
Windows PowerShell:
```bash
.\venv\Scripts\Activate.ps1
```
Mac/Linux:
```bash
source venv/bin/activate
```
5. Install dependencies

```bash
pip install -r requirements.txt
```

6. Run migrations
```bash
python manage.py migrate
```
7. Run development server
```bash
python manage.py runserver
```
## Future Improvements
- User authentication with JWT
- Role-based permissions
- Inventory reports and analytics
- Deployment to cloud platform(Heroku)