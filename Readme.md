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

Flask_Rabbitmq_wworker_system/

├── app.py

├── config.py

├── extensions.py

├── models.py

├── producer.py

├── README.md

├── requirements.txt

├── route_mobile_assignment.postman_collection.json

├── worker.py




# RabbitMQ Queue

Queue Name:
item_queue

RabbitMQ Dashboard:
http://localhost:15672


## Setup Instructions

1) Clone Repository
git clone (https://github.com/RajGuptta07/flask_celery_queue_project.git)

2) Create Virtual Environment
Windows :- python -m venv venv

Activate Virtual Environment using:- venv\Scripts\activate

3) Install Dependencies

  pip install -r requirements.txt

4) Start RabbitMQ
Using Docker :-

docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management

5) Run Flask Application :- 
python app.py

6) Run Celery Worker 

Open new terminal and activate virtual environment again.

Run :- celery -A worker worker --pool=solo --loglevel=info

7) Testing APIs

Import the following Postman collection into Postman:-

route_mobile_assignment.postman_collection.json

Then test:

POST /items
GET /test