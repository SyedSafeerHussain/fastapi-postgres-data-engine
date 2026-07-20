# Data Analytics Pipeline & API Engine

This repository contains a full-stack data application built to master the fundamental backend architecture required for **AI Automation Engineering**. It demonstrates a complete Client-Server model, integrating a relational database, a modern REST API, and data science transformation tools.

## ⚙️ Tech Stack
*   **Backend Framework:** FastAPI (Python)
*   **Database:** PostgreSQL (connected via `psycopg2`)
*   **Data Validation:** Pydantic
*   **Data Processing & Analytics:** Pandas
*   **Frontend:** Vanilla HTML, CSS, and JavaScript (Fetch API)

## 🏗️ System Architecture & Features

This project moves beyond simple CRUD operations by implementing an analytical data pipeline necessary for machine learning and automation environments:

1.  **Data Ingestion (POST):** Validates strict data types via Pydantic and executes parameterized SQL `INSERT` queries to safely store records.
2.  **Data Retrieval (GET):** Extracts records from PostgreSQL using `RealDictCursor` to ensure clean, dictionary-mapped JSON outputs.
3.  **Data Transformation (Analytics):** Bypasses standard SQL outputs by loading database rows into a **Pandas DataFrame**. It calculates aggregate statistics (e.g., overall averages, department-grouped averages) and serializes the processed Pandas objects back into clean JSON for API delivery.
4.  **Frontend Interface:** An asynchronous JavaScript interface that communicates directly with the FastAPI endpoints, proving the real-time interaction between a client and a database.

## 🚀 How to Run Locally

### 1. Database Setup
Ensure PostgreSQL is installed and running on your local machine. The application expects a database named `student_portal`. 
*Note: The FastAPI application includes a startup script that will automatically generate the required `students` table if it does not exist.*

### 2. Install Dependencies
```bash
pip install fastapi uvicorn psycopg2-binary pydantic pandas
