Inventory Management System – Group 4

A Django-based web application designed to manage inventory, products, categories, stock quantities, purchases, sales, and low-stock alerts.

Features

- Dashboard displaying product, category, stock unit, and low-stock statistics
- Product management (Create, Read, Update, Delete)
- Category management (Create, Read, Update, Delete)
- Search products by name, SKU, or category
- Record stock purchases and sales
- Automatically update stock quantities after transactions
- Prevent sales when available stock is insufficient
- Low-stock report
- SQLite database
- Responsive Bootstrap interface
- Django form validation
- Automated model tests

Technologies Used

- Python
- Django
- HTML and CSS
- Bootstrap
- SQLite
- Git and GitHub

Requirements

- Python 3.10 or newer
- pip
- Internet connection for Bootstrap CDN

Installation and Setup (Windows)

1. Download or clone the project from GitHub.

2. Open the "inventory_management_system" folder in VS Code (the folder containing "manage.py").

3. Open the VS Code terminal.

4. Create a virtual environment:
   
   "py -m venv venv"

5. Activate the virtual environment:
   
   "venv\Scripts\activate"

6. Install the required packages:
   
   "py -m pip install -r requirements.txt"

7. Apply database migrations:
   
   "py manage.py migrate"

8. Run the development server:
   
   "py manage.py runserver"

9. Open the application in your browser:
   
   "http://127.0.0.1:8000/"

Running Tests

Run the automated tests using:

"py manage.py test inventory"

The inventory application currently has five automated tests.

Admin Account (Optional)

Create an administrator account:

"py manage.py createsuperuser"

Then open:

"http://127.0.0.1:8000/admin/"

Main Application Pages

- "/" – Dashboard
- "/products/" – Products
- "/categories/" – Categories
- "/transactions/" – Stock Transactions
- "/low-stock/" – Low Stock Report

Database Models

- Category: Stores product category information.
- Product: Stores product details, SKU, price, and current stock quantity.
- StockTransaction: Records stock purchases and sales.

Group Members and Responsibilities

Update each member's responsibility according to the work they actually completed.

- Abdikarim – [Actual responsibility]
- Sakariye Maxamed – [Actual responsibility]
- Najax – [Actual responsibility]
- Abdiqadir – [Actual responsibility]
- Mubarik Mustafe – [Actual responsibility]

GitHub Collaboration

Each student should make at least three meaningful commits using their own GitHub account.

Examples of meaningful commit messages:

- "Create product and category models"
- "Build product CRUD pages"
- "Add stock purchase and sale tracking"
- "Improve dashboard statistics"
- "Add inventory model tests"

Notes

This project is developed for learning purposes. Before using it in production, configure a secure secret key, disable DEBUG mode, implement authentication and permissions, and review deployment settings.