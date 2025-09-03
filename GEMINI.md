# Gemini Agent Project: Centralizador Trimestral

This document provides a guide for the Gemini agent to understand and interact with the `centralizador-trimestral-agent` project.

## 1. Project Overview

The `centralizador-trimestral-agent` is a Python application designed to automate the process of reading student grade data from Excel files, processing it, and likely storing it in a PostgreSQL database. It acts as a "quarterly centralizer" for pedagogical records.

## 2. Core Technologies

- **Language:** Python
- **Database:** PostgreSQL
- **Data-Interchange:** Excel (`.xlsm`) files
- **Python Libraries:**
  - `openpyxl`: For reading data from Excel files.
  - `psycopg2` (assumed): For connecting to the PostgreSQL database.
  - `configparser`: For managing configuration from `.ini` files.

## 3. Project Structure

```
.
├── config/         # Configuration files (.ini, .sql)
│   ├── centralizador.ini
│   └── database.ini
├── data/           # Input Excel files
├── db/             # Database interaction logic (PostgreSQL)
├── excel/          # Excel reading and processing logic
├── services/       # Business logic services
├── utils/          # Utility scripts (helpers, logger)
├── main.py         # Main application entry point
└── setup.py        # Project setup script
```

## 4. Key Files & Logic

### `main.py`
This is the main entry point for the application. It likely orchestrates the entire process of reading from Excel and writing to the database.

### `excel/reader_centralizador_trimestral.py`
This class is responsible for reading a specific Excel sheet (`centralizador trimestral`). It extracts student grades for different dimensions (Ser, Saber, Hacer, Decidir) and other relevant data.

### `db/postgres.py` & `db/queries.py`
These files manage the connection to the PostgreSQL database and contain the SQL queries needed to interact with it.

### `config/*.ini`
- `centralizador.ini`: Configures the cell coordinates (rows, columns) for reading the Excel file.
- `database.ini`: Contains the connection details for the PostgreSQL database (host, user, password, etc.).

## 5. Agent Instructions

- **To run the project:** Execute `python main.py`.
- **To modify Excel reading logic:** Edit files in the `excel/` directory.
- **To change database queries:** Modify `db/queries.py`.
- **To adjust configuration:** Update the `.ini` files in the `config/` directory. Do not commit sensitive information from `database.ini`.
