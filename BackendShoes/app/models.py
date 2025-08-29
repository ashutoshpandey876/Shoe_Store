from . import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), default='user')

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'role': self.role
        }
class Shoe(db.Model):
    __tablename__='shoes'
    id = db.Column(db.Integer, primary_key=True)
    brand = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=False)
    gender=db.Column(db.String(100),nullable=False)
    price = db.Column(db.Float, nullable=False)
    imageURL = db.Column(db.String(255))

    sizes = db.relationship('ShoeSize', backref='shoe', cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "brand": self.brand,
            "gender":self.gender,
            "category": self.category,
            "price": self.price,
            "imageURL": self.imageURL,
            "sizes": [size.to_dict() for size in self.sizes]
        }


class ShoeSize(db.Model):
    __tablename__ = 'shoe_sizes'
    
    shoe_id = db.Column(db.Integer, db.ForeignKey('shoes.id'), primary_key=True)
    size = db.Column(db.String(10), primary_key=True)  
    quantity = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            "size": self.size,
            "quantity": self.quantity
        }