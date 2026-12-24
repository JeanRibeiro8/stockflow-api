# 📦 StockFlow API

### Inventory Management REST API

A RESTful inventory management API built with **Python, Django REST Framework, and PostgreSQL**.

StockFlow API provides a structured solution for managing products, suppliers, inventory movements, purchase orders, and low-stock monitoring.

The project focuses on business rules, relational data modeling, transactional operations, data validation, and automated testing.

<br />

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django%20REST%20Framework-API-red?style=for-the-badge)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

<br />

---

## 📸 Preview

<div align="center">

### API Preview

![Stockflow Preview](./docs/img/movement-create.png)

![Stockflow Preview](./docs/img/product-list.png)

![Stockflow Preview](./docs/img/pytest.png)

</div>

> **Live Demo:** []
> **Repository:** [https://github.com/JeanRibeiro8/stockflow-api]

---

## 📌 About the Project

**StockFlow API** is a backend-focused inventory management system designed to handle common inventory operations through a RESTful API.

The application centralizes product and supplier management, stock movements, purchase orders, and low-stock reporting.

Its main purpose is to demonstrate how backend applications can enforce business rules while maintaining data consistency and reliable inventory records.

The project uses **Django REST Framework** to expose API endpoints and **PostgreSQL** as its relational database.

A service layer handles critical business operations, while atomic database transactions help maintain consistency during stock updates and purchase order receiving.

> **Project focus:** REST API development, relational database modeling, business logic, data validation, transaction management, concurrency considerations, and automated testing.

---

## ✨ Features

### 📦 Product Management

- Create, retrieve, update, and delete products.
- Unique SKU validation.
- Product descriptions and pricing.
- Current stock quantity.
- Minimum stock threshold.
- Supplier association.
- Search and filtering.
- Ordering and pagination.

### 🏢 Supplier Management

- Supplier CRUD operations.
- Supplier information management.
- Relationships between suppliers and products.

### 📊 Inventory Management

- Register stock entries.
- Register stock exits.
- Automatically update product quantities.
- Maintain stock movement history.
- Prevent negative stock quantities.
- Validate movement types and quantities.
- Execute critical stock operations using atomic transactions.

### 🛒 Purchase Order Management

- Create and manage purchase orders.
- Associate products with purchase orders.
- Manage purchase order items and quantities.
- Support purchase order statuses:
  - `PENDING`
  - `RECEIVED`
  - `CANCELLED`
- Receive pending purchase orders.
- Automatically increase product stock when an order is received.
- Generate stock movement records during order receiving.
- Prevent duplicate purchase order receiving.

### ⚠️ Low Stock Monitoring

- Identify products whose current quantity is less than or equal to their minimum stock threshold.
- Provide a dedicated endpoint for low-stock reporting.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.11** | Main programming language |
| **Django 5.2** | Backend framework and application structure |
| **Django REST Framework** | REST API development and endpoint handling |
| **PostgreSQL 15** | Relational database management |
| **Django ORM** | Database queries and relationship management |
| **Pytest** | Automated testing framework |
| **pytest-django** | Django integration for Pytest |
| **django-filter** | API filtering |
| **python-dotenv** | Environment variable management |
| **Git & GitHub** | Version control and source code management |

---

## 🧠 Backend Engineering Concepts Practiced

StockFlow API was developed as a practical environment for strengthening backend engineering skills through a realistic inventory management scenario.

### REST API Design

- Resource-based endpoint organization.
- HTTP methods and status codes.
- CRUD operations.
- Request and response serialization.
- API validation and error handling.
- Search, filtering, ordering, and pagination.

### Relational Database Modeling

The application uses PostgreSQL to manage relationships between business entities.

The main entities include:

- Products
- Suppliers
- Stock movements
- Purchase orders
- Purchase order items

Django ORM is used to define relationships and perform database operations.

### Business Logic and Service Layer

Critical inventory operations are separated from endpoint handling through a service layer.

This approach helps keep business rules organized and avoids concentrating complex operations directly inside views.

Examples include:

- Stock entry and exit processing.
- Stock quantity validation.
- Purchase order receiving.
- Automatic inventory updates.
- Stock movement record generation.

### Database Transactions

Atomic database transactions are used for critical operations that modify multiple related records.

For example, receiving a purchase order involves updating product quantities and creating corresponding stock movement records.

Using transactions helps ensure that these related changes are committed together or rolled back if an operation fails.

### Concurrency Control

`select_for_update()` is used during critical stock operations to lock selected database rows within a transaction.

This helps prevent conflicting concurrent updates to the same product stock.

### Data Validation

Serializers and business rules validate incoming API data.

Examples include:

- Unique product SKUs.
- Positive stock movement quantities.
- Valid movement types.
- Sufficient stock before registering an exit.
- Valid purchase order receiving operations.

### Automated Testing

Pytest and pytest-django are used to validate application behavior and business rules through automated tests.

---

## 🗄️ Inventory Data Management

One important design decision in StockFlow API is the separation between the current product quantity and the historical record of stock movements.

### Current Stock — `Product.quantity`

Stores the current available quantity of each product.

This field represents the latest inventory state and is updated through validated stock operations.

### Stock History — `StockMovement`

Stores historical records of inventory entries and exits.

Each movement records information such as:

- Product.
- Movement type.
- Quantity.
- Reason.
- Creation timestamp.

### Why Separate Them?

Keeping current stock and historical movements as separate responsibilities provides several benefits:

- Faster access to current inventory quantities.
- Historical records of inventory changes.
- Better traceability of stock operations.
- A clearer distinction between current state and transaction history.
- Support for auditing inventory changes.

This structure makes inventory operations easier to maintain and understand.

---

## 🔌 API Endpoints

The API exposes endpoints organized around the application's main business resources.

### Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/products/` | List products |
| POST | `/api/products/` | Create product |
| GET | `/api/products/{id}/` | Retrieve product |
| PUT/PATCH | `/api/products/{id}/` | Update product |
| DELETE | `/api/products/{id}/` | Delete product |

### Suppliers

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/suppliers/` | List suppliers |
| POST | `/api/suppliers/` | Create supplier |
| GET | `/api/suppliers/{id}/` | Retrieve supplier |
| PUT/PATCH | `/api/suppliers/{id}/` | Update supplier |
| DELETE | `/api/suppliers/{id}/` | Delete supplier |

### Inventory

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/inventory/movements/` | List stock movements |
| POST | `/api/inventory/movements/create/` | Register stock movement |

### Purchase Orders

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/purchases/purchase-orders/` | List purchase orders |
| POST | `/api/purchases/purchase-orders/` | Create purchase order |
| GET | `/api/purchases/purchase-order-items/` | List purchase order items |
| POST | `/api/purchases/purchase-order-items/` | Create purchase order item |
| POST | `/api/purchases/purchase-orders/{id}/receive/` | Receive purchase order |

### Reports

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/reports/low-stock/` | Retrieve low-stock report |

### Product Listing Parameters

The product listing endpoint supports the following query parameters:

| Parameter | Example | Description |
|---|---|---|
| Search | `?search=Wireless` | Search products |
| Supplier | `?supplier=1` | Filter by supplier |
| Ordering | `?ordering=price` | Order by price ascending |
| Ordering | `?ordering=-price` | Order by price descending |
| Pagination | `?page=2` | Retrieve a specific page |

Pagination is page-based, with **10 records per page**.

---

## 🧪 API Usage Examples

The following examples demonstrate the main inventory operations.

### Create a Supplier

**POST** `/api/suppliers/`

```json
{
  "name": "Tech Supplies Ltd",
  "email": "contact@techsupplies.com",
  "phone": "11999999999",
  "address": "São Paulo, Brazil"
}
```

### Create a Product

**POST** `/api/products/`

```json
{
  "name": "Wireless Keyboard",
  "sku": "KEYBOARD001",
  "description": "Wireless mechanical keyboard",
  "price": "249.90",
  "supplier": 1
}
```

> Product quantity is read-only through the product serializer. Stock changes must be performed through inventory movements or purchase order receiving.

### Register a Stock Entry

**POST** `/api/inventory/movements/create/`

```json
{
  "product": 1,
  "movement_type": "ENTRY",
  "quantity": 20,
  "reason": "Initial stock replenishment"
}
```

### Register a Stock Exit

**POST** `/api/inventory/movements/create/`

```json
{
  "product": 1,
  "movement_type": "EXIT",
  "quantity": 5,
  "reason": "Product sold"
}
```

The API validates available stock before allowing an exit.

### Create a Purchase Order

**POST** `/api/purchases/purchase-orders/`

```json
{
  "supplier": 1
}
```

### Create a Purchase Order Item

**POST** `/api/purchases/purchase-order-items/`

```json
{
  "purchase_order": 1,
  "product": 1,
  "quantity": 15,
  "unit_price": "220.00"
}
```

### Receive a Purchase Order

**POST** `/api/purchases/purchase-orders/1/receive/`

Receiving a pending purchase order triggers the inventory update and generates the corresponding stock movement records.

The operation also prevents the same purchase order from being received more than once.

---

## 🧩 Project Structure

The project follows a Django application structure organized by business responsibility.

```text
stockflow-api/
├── config/
├── products/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── inventory/
│   ├── models.py
│   ├── services.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── purchases/
│   ├── models.py
│   ├── services.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── reports/
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── manage.py
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
└── README.md
```

### `config/`

Contains the Django project configuration, settings, and main URL configuration.

### `products/`

Responsible for product and supplier management, including models, serializers, API endpoints, and tests.

### `inventory/`

Responsible for stock movements and inventory operations, including the service layer for stock business rules.

### `purchases/`

Responsible for purchase orders, purchase order items, and receiving operations.

### `reports/`

Contains reporting endpoints, including low-stock monitoring.

### `services.py`

Contains business operations separated from the API views, keeping critical inventory logic organized.

### `tests.py`

Contains automated tests for the behavior of each application.

---

## 🔄 Application Architecture

StockFlow API follows a layered approach in which API requests are handled by Django REST Framework and business operations are organized around the application's domain responsibilities.

```text
              API Request
                   |
                   v
          Django REST Framework
                   |
                   v
          Views / ViewSets
                   |
                   v
              Serializers
          Validation & Conversion
                   |
                   v
             Service Layer
             Business Rules
                   |
                   v
             Django ORM
                   |
                   v
              PostgreSQL
```

For critical inventory operations, the service layer uses database transactions to coordinate related changes.

### Example: Purchase Order Receiving

```text
       Receive Purchase Order
                  |
                  v
        Validate Order Status
                  |
                  v
         Start Transaction
                  |
                  v
       Lock Relevant Product Rows
                  |
                  v
        Update Product Quantities
                  |
                  v
       Create Stock Movement Records
                  |
                  v
       Mark Purchase Order Received
                  |
                  v
          Commit Transaction
```

If an operation fails, the transaction can be rolled back to avoid partially applied inventory changes.

---

## 🧗 Development Challenges & Solutions

### 📦 Maintaining Stock Consistency

Inventory quantities must remain consistent when products enter or leave stock.

**Approach:**

Stock updates are performed through validated inventory operations instead of allowing direct quantity modification through the product serializer.

---

### 🔒 Preventing Concurrent Stock Update Conflicts

Concurrent inventory operations can affect the same product quantity.

**Approach:**

Critical operations use atomic transactions and `select_for_update()` to help coordinate concurrent updates to product records.

---

### 🧾 Maintaining Inventory History

Updating product quantities alone does not provide a historical record of inventory changes.

**Approach:**

The application separates current stock from stock movement history, recording entries and exits as individual records.

---

### 🛒 Receiving Purchase Orders Safely

Receiving an order involves multiple related database changes, including product quantity updates and stock movement creation.

**Approach:**

Purchase order receiving is handled through a service operation using atomic transactions, with validation to prevent duplicate receiving.

---

### ⚠️ Enforcing Business Rules

Invalid inventory operations can lead to inconsistent data.

**Approach:**

Serializers and business logic validate quantities, movement types, available stock, and purchase order status before applying changes.

---

### 🧪 Testing Business Logic

Inventory systems require more than testing whether endpoints return successful HTTP responses.

**Approach:**

Automated tests validate business behavior, including stock updates, invalid operations, purchase order receiving, and low-stock reporting.

---

## 🚀 Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.11
- PostgreSQL 15
- Git

### 1. Clone the repository

```bash
git clone https://github.com/JeanRibeiro8/stockflow-api.git
```

### 2. Navigate to the project

```bash
cd stockflow-api
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Create the PostgreSQL database

Open the PostgreSQL shell:

```bash
sudo -u postgres psql
```

Create a database and a dedicated user:

```sql
CREATE DATABASE stockflow_db;

CREATE USER stockflow_user WITH PASSWORD 'your_secure_password';

GRANT ALL PRIVILEGES ON DATABASE stockflow_db TO stockflow_user;

\c stockflow_db

GRANT ALL ON SCHEMA public TO stockflow_user;
```

Exit PostgreSQL:

```sql
\q
```

### 7. Configure environment variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=stockflow_db
DB_USER=stockflow_user
DB_PASSWORD=your_secure_password
DB_HOST=localhost
DB_PORT=5432
```

The `.env` file contains local configuration and credentials. It should not be committed to the repository.

Use `.env.example` as a reference when configuring the application.

### 8. Run database migrations

```bash
python manage.py migrate
```

### 9. Start the development server

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

---

## 🧪 Automated Testing

StockFlow API uses **Pytest** and **pytest-django** to validate application behavior.

The test suite uses Django's test database to execute tests without relying on the production database.

### Tested Scenarios

The automated tests cover:

- Supplier creation.
- Product creation and default stock.
- Product SKU uniqueness.
- Product stock protection.
- Stock entries and exits.
- Insufficient stock validation.
- Invalid stock movement validation.
- Purchase order creation and receiving.
- Duplicate purchase order receiving prevention.
- Cancelled purchase order validation.
- Low-stock reporting.

### Run the Test Suite

```bash
pytest -v
```

The tests help verify that the API's business rules behave as expected and that critical inventory operations maintain data consistency.

---

## 📚 What I Learned

StockFlow API provided practical experience developing a backend application around real business rules instead of focusing only on basic CRUD operations.

The project strengthened my understanding of:

- **Django REST Framework** through serializers, ViewSets, APIViews, and endpoint organization.
- **Relational database modeling** through relationships between products, suppliers, stock movements, and purchase orders.
- **Django ORM** through database queries and relationship management.
- **Service layer architecture** through separation of business operations from request handling.
- **Database transactions** through atomic operations involving multiple related records.
- **Concurrency control** through the use of `select_for_update()`.
- **Data validation** through serializers and business rules.
- **Inventory management** through stock entries, exits, and purchase order receiving.
- **Automated testing** through Pytest and pytest-django.
- **REST API design** through resource organization, HTTP methods, filtering, ordering, and pagination.

Most importantly, this project helped me understand that backend development involves more than creating endpoints. It requires designing reliable business operations, protecting data consistency, and validating application behavior through automated tests.

---

## 👨‍💻 Author

<div align="center">

### Jean Ribeiro

**Junior Full Stack Developer**

🇧🇷 Brazil · Open to professional opportunities in Brazil

This project was developed as part of my backend development portfolio, focusing on **Python, Django REST Framework, PostgreSQL, and practical backend engineering concepts**.

<br />

[![Portfolio](https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=google-chrome&logoColor=white)](https://jeanribeiro8.github.io/JeanRibeiro/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/JeanRibeiro8)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jean-ribeiro-9a3792267/)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:jeanrsantos10@gmail.com)

</div>

---

<div align="center">

**StockFlow API** · Python + Django REST Framework + PostgreSQL

Built as a backend portfolio project by **Jean Ribeiro**

</div>