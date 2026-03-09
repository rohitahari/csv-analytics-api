CSV Analytics API
A lightweight API service that analyzes uploaded CSV files and returns structured analytics such as dataset size, column information, and statistical summaries.
Built with FastAPI and Pandas to demonstrate backend API development and data processing services.

Features
Upload CSV files via API
Automatic dataset analysis
Summary statistics generation
Column detection
JSON responses with analytics results

Tech Stack
Backend Framework: FastAPI
Data Processing: Pandas
Server: Uvicorn

API Workflow
Client uploads CSV file
 ↓
 API processes dataset
 ↓
 Analytics results generated
 ↓
 JSON response returned

Installation
Clone the repository:
git clone https://github.com/rohitahari/csv-analytics-api.git
Navigate into the project directory:
cd csv-analytics-api
Install dependencies:
pip install -r requirements.txt
Run the API server:
uvicorn main:app --reload

API Endpoints
GET /
Returns API status.
POST /analyze
Upload a CSV file and receive analytics including:
Total rows
Column names
Summary statistics

Example Response
{ "total_rows": 1200, "columns": ["date", "product", "sales"], "summary": { "sales": { "mean": 153.2, "max": 420 } } }

Project Structure
csv-analytics-api/
├── main.py
 ├── requirements.txt
 └── README.md

Learning Objectives
This project demonstrates:
File upload handling in APIs
Data analysis using Pandas
Building REST APIs with FastAPI
Returning structured JSON responses

Author
Rohit Ahari

