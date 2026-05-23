from extensions import db

class Item(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    item = db.Column(db.String(20), nullable=False)

    status = db.Column(db.String(20), nullable=False)