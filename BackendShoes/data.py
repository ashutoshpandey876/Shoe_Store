from app import db,create_app
from app.models import Shoe, ShoeSize ,User 

sample_shoes=[
    {
        "brand":"NIKE",
        "gender":"MEN",
        "category":"RUNNING",
        "sizes": [
            {"size": 6, "quantity": 10},
            {"size": 7, "quantity": 15},
            {"size": 8, "quantity": 10}
        ],
        "price":129,
        "imageURL": "https://static.nike.com/a/images/c_limit,w_592,f_auto/t_product_v1/i1-665455a5-45de-40fb-945f-c1852b82400d/react-infinity-run-flyknit-mens-running-shoe-zX42Nc.jpg",
    },
    {
        "brand":"NIKE",
        "gender":"WOMEN",
        "category":"RUNNING",
        "sizes": [
            {"size": 5, "quantity": 10},
            {"size": 6, "quantity": 15},
            {"size": 7, "quantity": 10}
        ],
        "price":129,
        "imageURL": "https://static.nike.com/a/images/c_limit,w_592,f_auto/t_product_v1/i1-33b0a0a5-c171-46cc-ad20-04a768703e47/air-zoom-pegasus-37-womens-running-shoe-Jl0bDf.jpg",
    },
    {
        "brand":"NIKE",
        "gender":"WOMEN",
        "category":"RUNNING",
        "sizes": [
            {"size": 5, "quantity": 10},
            {"size": 6, "quantity": 15},
            {"size": 7, "quantity": 10}
        ],
        "price":159,
        "imageURL": "https://static.nike.com/a/images/c_limit,w_592,f_auto/t_product_v1/99a7d3cb-e40c-4474-91c2-0f2e6d231fd2/joyride-run-flyknit-womens-running-shoe-HcfnJd.jpg",
    },
    {
        "brand":"NIKE",
        "gender":"WOMEN",
        "category":"FOOTBALL",
        "imageURL": "https://static.nike.com/a/images/c_limit,w_592,f_auto/t_product_v1/9dda6202-e2ff-4711-9a09-0fcb7d90c164/mercurial-vapor-13-elite-fg-firm-ground-soccer-cleat-14MsF2.jpg",

        "sizes": [
            {"size": 5, "quantity": 10},
            {"size": 6, "quantity": 15},
            {"size": 7, "quantity": 10}
        ],
        "price":99
    },
    


]

def input_data():
    app = create_app()
    with app.app_context():
        # Create tables if they don't exist
        db.create_all()

        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin = User(username='admin', password='admin123', role='admin')
            db.session.add(admin)
            db.session.commit()
            print("✅ Admin user created.")
        else:
            print("⚠️ Admin already exists.")

        # Check if data already exists to prevent duplicates
        if Shoe.query.first():
            print("Sample data already exists, skipping seeding.")
            return

        for item in sample_shoes:
            shoe = Shoe(
                brand=item["brand"],
                category=item["category"],
                price=item["price"],
                gender=item["gender"],
                imageURL=item["imageURL"],
            )
            db.session.add(shoe)
            db.session.flush()  

            for size in item.get("sizes", []):
                shoe_size = ShoeSize(
                    shoe_id=shoe.id,
                    size=size["size"],
                    quantity=size["quantity"]
                )
                db.session.add(shoe_size)

        db.session.commit()
        print(" Sample data inserted successfully!")

if __name__ == "__main__":
    input_data()