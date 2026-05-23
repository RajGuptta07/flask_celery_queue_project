from celery import Celery
from flask import Flask

from extensions import db
from models import Item
from config import BROKER_URL , DATABASE_URL , QUEUE_NAME



celery = Celery(
    'worker',
    broker=BROKER_URL
)

celery.conf.task_default_queue = QUEUE_NAME

flask_app = Flask(__name__)

flask_app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
flask_app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(flask_app)

@celery.task
def process_item(data):

    item_id = data['id']

    with flask_app.app_context():

        item = Item.query.filter_by(id=item_id).first()

        if item:

            item.status = 'completed'

            db.session.commit()

            print(f"Updated item {item_id} to completed")