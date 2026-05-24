# Flask + Celery + RabbitMQ 

## Project Overview

This project demonstrates asynchronous task processing using Flask, Celery, RabbitMQ, SQLite and Python threading.

Features implemented:
- Flask Producer API
- RabbitMQ Queue Integration
- Celery Worker Consumer
- SQLite Database Operations using SQLAlchemy
- Concurrent External API Requests using ThreadPoolExecutor


# Tech Stack

- Python
- Flask
- Celery
- RabbitMQ
- SQLite
- SQLAlchemy
- Requests
- ThreadPoolExecutor

# Project Structure

```text
Flask_RabbitMQ_Worker_System/
│
├── app.py
│  
│
├── worker.py
│  
│
├── producer.py
│  
│
├── models.py
│  
│
├── extensions.py
│  
│
├── config.py
│  
│
├── requirements.txt
│  
│
├── README.md
│   
│
├── route_mobile_assignment.postman_collection.json
│   
│
└── instance/
  
```




# RabbitMQ Queue

Queue Name: -
item_queue

RabbitMQ Dashboard:
http://localhost:15672


## Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/RajGuptta07/flask_celery_queue_project.git
```

---

### 2. Create Virtual Environment

#### Windows

```bash
python -m venv venv
```

Activate Virtual Environment:

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---


### 4. Start RabbitMQ Using Docker

```bash
docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management
```

---

### 5. Run Flask Application

```bash
python app.py
```

---

### 6. Run Celery Worker

Open new terminal and activate virtual environment again.

```bash
celery -A worker worker --pool=solo --loglevel=info
```

---


### 7. Testing APIs

Import Postman collection:

```text
route_mobile_api_endpoint.postman_collection.json
```

Test APIs:
- POST /items
- GET /test


# We can use DB Browser (SQLite) to check the status of our tables.

```Database Without Running Celery Worker```

![alt text](<Screenshot 2026-05-24 055325.png>)

```Database after running ccelery```

![alt text](<Screenshot 2026-05-24 055639.png>)