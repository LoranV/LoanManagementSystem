# Loan Management System

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-Web_Framework-000000?logo=flask) ![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?logo=mysql&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?logo=javascript&logoColor=black)

A full-stack educational web application for managing loans, repayments, customer accounts and transaction records. Built with Python, Flask and MySQL, the project separates presentation, business logic and database access into dedicated modules.

## Features

| Customers | Administration |
| --- | --- |
| Register, sign in and sign out | Administrator dashboard |
| View and update personal details | Loan overview |
| Apply for loans | Borrower overview |
| View loan balances | |
| Make repayments and close loans | |
| View transaction history | |
| Change account password | |

## Technology stack

| Layer | Technology |
| --- | --- |
| Backend | Python 3, Flask |
| Frontend | HTML, CSS, JavaScript, Jinja templates |
| Database | MySQL, MySQL Connector/Python |
| Authentication | Flask sessions, password hashing |
| Testing | Python `unittest` |
| Version control | Git and GitHub |

## Architecture

```mermaid
flowchart TD
    A[Browser] <-->|HTTP GET / POST| B[Flask routes and templates]
    B --> C[Service layer]
    B --> D[Data access layer]
    C --> D
    C --> E[Domain models]
    D --> F[Database connection]
    F <--> G[(MySQL)]
```

The application uses a layered design with object-oriented domain models and Data Access Objects (DAOs). Flask routes handle requests and render HTML templates; services encapsulate business operations, while DAOs handle database access. Some routes also access DAOs directly.

## Project structure

```text
LoanManagementSystem/
├── connection/       # MySQL connection utility
├── dao/              # Authentication, customer, loan and transaction DAOs
├── model/            # User, Customer, Loan and Transaction classes
├── services/         # Authentication, loan, profile and transaction logic
├── static/           # CSS, JavaScript and images
├── templates/        # HTML/Jinja views and reusable components
├── tests/            # Authentication-related tests
└── main.py           # Flask application and routes
```

### Design principles

- **Object-oriented programming:** domain entities represented by Python classes, including `Customer` inheriting from `User`.
- **Separation of concerns:** presentation, business operations and persistence are organised into distinct modules.
- **DAO pattern:** dedicated classes provide access to customer, loan and transaction records.
- **Reusable templates:** shared layouts and components reduce duplication across pages.

## Getting started

### Prerequisites

- Python 3
- MySQL Server
- Git

### Local setup

```bash
git clone https://github.com/LoranV/LoanManagementSystem.git
cd LoanManagementSystem
python3 -m venv .venv
source .venv/bin/activate
pip install Flask mysql-connector-python
```

On Windows, activate the environment with `.venv\Scripts\activate` instead.

Create a local MySQL database with the tables and columns expected by the DAO classes. Configure the connection settings in `connection/ConnectionUtil.py`. A standalone SQL schema and dependency lock file are not currently provided, so database setup requires manual configuration.

```bash
python main.py
```

Open <http://127.0.0.1:5000> in your browser.

## Application routes

| Route | HTTP method(s) | Purpose |
| --- | --- | --- |
| `/` | GET | Landing page |
| `/login` | GET, POST | Sign in |
| `/register` | POST | Create an account |
| `/dashboard` | GET, POST | Dashboard |
| `/my-loans` | GET, POST | View and apply for loans |
| `/admin/loans` | GET, POST | Administrator loan overview |
| `/borrowers` | GET, POST | Borrower overview |
| `/payments` | GET, POST | Payment and transaction views |
| `/payments/make` | POST | Make a repayment |
| `/payments/close` | POST | Close a loan |
| `/profile` | GET, POST | View or update profile |
| `/profile/password` | POST | Change password |
| `/logout` | GET, POST | Sign out |

These are server-rendered web routes using HTML forms and redirects, rather than a standalone JSON REST API.

## Testing

The repository includes authentication-related tests using Python's `unittest` framework. Configure a separate disposable test database before running them, as the tests interact with the data access layer.

```bash
python -m unittest discover -s tests -p '*Tests.py'
```

## Future improvements

- Add a reproducible SQL schema and dependency manifest.
- Move secrets and database configuration into environment variables.
- Use a dedicated password hashing algorithm and strengthen server-side authorisation.
- Expand automated test coverage for repayments, loan closure and access control.
- Introduce resource-oriented JSON API endpoints where needed.

## Project context

Developed as an academic software development project demonstrating full-stack development, object-oriented design, relational databases and maintainable application structure. This is an educational prototype, not a production-ready financial service.

**Author:** [LoranV](https://github.com/LoranV)
