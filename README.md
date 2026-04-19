# 📊 LLM → SQL Data Assistant

An application that allows users to ask questions in natural language and get insights from a database.
The system uses an LLM to translate user questions into SQL, executes the query, and returns a human-readable answer.

---

## 🚀 Architecture

The application is composed of four main services:

* **Frontend (Streamlit)**
  Chat-based UI for user interaction

* **Backend API (FastAPI)**
  Handles requests, generates SQL using LLM, queries the database, and returns answers

* **ETL Service**
  Reads CSV data from LocalStack (S3) and loads it into MySQL

* **Database (MySQL)**
  Stores structured sales data

* **LocalStack (S3)**
  Simulates AWS S3 locally for data ingestion

---

## 🧠 Flow

1. User enters a question in the UI
2. UI sends request to API
3. API:

   * Generates SQL using LLM
   * Executes query on MySQL
   * Converts result into human-readable answer
4. UI displays the answer

---

## 📁 Project Structure

```
Chatbot/
├── API/
├── Database/
├── Database_manager/
├── Frontend_UI/
├── localstack/
├── docker-compose.yml
```

## Project Containers

```
romman1998/chatbot-frontend:1.0.0 
romman1998/chatbot-api:1.0.0 
romman1998/chatbot-localstack:1.0.0 
romman1998/chatbot-etl:1.0.0 
mysql
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd project
```

---

### 2. Edit the docker-compose.yaml

```
OPENAI_API_KEY=your_api_key
LOCALSTACK_AUTH_TOKEN=your_auth_key
```

---

### 3. Build and run

```bash
docker compose up -d 
```

---

## 🌐 Access

* UI: http://localhost:8502
* API: http://localhost:8000

---

## 🗄️ Database

### Schema

![Schema](images/Schema.png)

* MySQL runs inside Docker
* Default credentials:

  * User: `root`
  * Password: `password`
  * Database: `sales`

### Queries
* What is the average total value of an order?
    * SELECT avg(TotalPrice) AS "Average Order" FROM Shipment;

* What is the average total revenue for each month of the year?
  * SELECT YEAR(OrderDate) AS Year, MONTH(OrderDate) AS Month, AVG(TotalPrice) AS AverageRevenue FROM Shipment AS s GROUP BY Year, Month Order By 1,2;

* Who is the highest paying customer:
  * SELECT c.CustomerName AS "Customer Name", sum(s.TotalPrice) AS "Total Amount Paid" FROM Shipment s JOIN Customers c ON s.CustomerID=c.CustomerID group by s.CustomerID ORDER BY 2 DESC LIMIT 1;

---

## 📦 ETL

* Reads `sales.csv` from LocalStack S3 bucket
* Cleans and processes data
* Inserts into MySQL tables:

  * Customers
  * Orders
  * Products
  * Shipment

---

## ☁️ LocalStack

* Simulates S3 locally
* Bucket is created automatically via init script
* sales.csv is copied inside the bucket automatically via init script 

---

## 🧪 Troubleshooting

### DB connection issues

* Ensure containers are on same network
* Use `db` as host (not localhost)
* Add retry logic in ETL

### DB type issues

* Convert the date into readible format
* fill empty postal codes


### LocalStack issues

* Ensure correct endpoint: `http://localstack:4566`
* Check init scripts execution
* Localstack needs Auth Key

### API errors

* Verify `OPENAI_API_KEY` is set correctly

---

## 🚀 Future Improvements

* Imporve logs
* Reduce image size
* Ability to change the sales.csv
* Better date handling

---

## 👨‍💻 Author

Romman
