from flask import Blueprint,request,jsonify
from .models import Shoe,ShoeSize,User
from . import db

auth_bp=Blueprint('auth',__name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Username and password required'}), 400

    if username == 'admin':
        return jsonify({'error': 'Username not allowed'}), 403

    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'User already exists'}), 409

    new_user = User(username=username, password=password, role='user')
    db.session.add(new_user)
    db.session.commit()

    return jsonify(new_user.to_dict()), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username, password=password).first()

    if not user:
        return jsonify({'error': 'Invalid credentials'}), 401

    return jsonify(user.to_dict()), 200

@auth_bp.route('/shoes', methods=['GET'])
def get_shoes():
    shoes = Shoe.query.all()
    return jsonify([shoe.to_dict() for shoe in shoes])

@auth_bp.route('/shoes/<int:shoe_id>', methods=['GET'])
def get_shoe(shoe_id):
    shoe = Shoe.query.get(shoe_id)
    if shoe:
        return jsonify(shoe.to_dict())
    return jsonify({'message': 'Shoe not found'}), 404


@auth_bp.route('/shoes', methods=['POST'])
def add_shoe():
    data = request.json
    shoe = Shoe(
        brand=data.get('brand'),
        gender=data.get('gender'),
        category=data.get('category'),
        price=data.get('price'),
        imageURL=data.get('imageURL'),
        
    )
    db.session.add(shoe)
    db.session.flush()  

    
    sizes = data.get('sizes', [])
    for s in sizes:
        size_entry = ShoeSize(
            shoe_id=shoe.id,
            size=s.get('size'),
            quantity=s.get('quantity', 0)
        )
        db.session.add(size_entry)

    db.session.commit()
    return jsonify(shoe.to_dict()), 201

@auth_bp.route('/shoes/<int:shoe_id>', methods=['PUT'])
def update_shoe(shoe_id):
    shoe = Shoe.query.get(shoe_id)
    if not shoe:
        return jsonify({'message': 'Shoe not found'}), 404
    
    data = request.json
    shoe.brand = data.get('brand', shoe.brand)
    shoe.category = data.get('category', shoe.category)
    shoe.price = data.get('price', shoe.price)
    shoe.gender=data.get('gender',shoe.gender)
    shoe.imageURL= data.get('imageURL', shoe.imageURL)
    db.session.commit()

    sizes = data.get('sizes', [])
    for s in sizes:
        size_entry = ShoeSize.query.filter_by(shoe_id=shoe.id, size=s.get('size')).first()
        if size_entry:
            size_entry.quantity = s.get('quantity', size_entry.quantity)
        else:
            new_size = ShoeSize(
                shoe_id=shoe.id,
                size=s.get('size'),
                quantity=s.get('quantity', 0)
            )
            db.session.add(new_size)
    
    db.session.commit()
    return jsonify(shoe.to_dict())

@auth_bp.route('/shoes/<int:shoe_id>', methods=['DELETE'])
def delete_shoe(shoe_id):
    shoe = Shoe.query.get(shoe_id)
    if not shoe:
        return jsonify({'message': 'Shoe not found'}), 404
    
    db.session.delete(shoe)
    db.session.commit()
    return jsonify({'message': 'Shoe deleted successfully'})