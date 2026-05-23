from flask import Flask, request, jsonify

from extensions import db
from models import Item
from producer import send_to_queue

import time
import requests
from config import DATABASE_URL
from concurrent.futures import ThreadPoolExecutor

    
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/')
def index():
    return "Server is running"


@app.route('/items', methods=['POST'])
def create_item():

    data = request.get_json()

    item_name = data.get("item")

    if not item_name:
        return jsonify({
            "error": "Item is required"
        }), 400

    new_item = Item(
        item=item_name,
        status='pending'
    )

    db.session.add(new_item)
    db.session.commit()

    payload = {
        "id": new_item.id,
        "item": item_name
    }

    send_to_queue(payload)
   

    return jsonify({
        "message": "Item inserted successfully"
    }), 202

def hit_external_api(delay_value):

    url = f"https://httpbin.org/delay/{delay_value}"

    response = requests.get(url)

    print(response.status_code)
   

@app.route('/test', methods=['GET'])
def test_threading():

    delay_value = request.args.get('delay_value')

   
    if not delay_value:
        return jsonify({
            "error": "delay_value is required"
        }), 400

    delay_value = int(delay_value)

    start_time = time.time()   

    with ThreadPoolExecutor(max_workers=5) as executor:


        futures = []

        for i in range(5):
            future = executor.submit(
                hit_external_api,
                delay_value
        )
            
            futures.append(future)

        for future in futures:
            future.result()

        end_time = time.time()

        total_time = round(end_time - start_time, 2)

    return jsonify({
        "time_taken": round(total_time, 2)
    }), 200


if __name__ == '__main__':
    app.run(debug=True)