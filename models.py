from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime


db = SQLAlchemy()

# Example User model (Expand with more fields as needed)
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128)) # Store hashed passwords ONLY
    name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    dob = db.Column(db.Date) # Date of Birth
    address = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Example relationship to Orders (define Order model first)
    # orders = db.relationship('Order', backref='customer', lazy=True)

    # Required methods for Flask-Login (if used)
    def get_id(self):
        return str(self.id)

    def __repr__(self):
        return f'<User {self.email}>'

# Example Medicine model (Expand as needed)
class Medicine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False, index=True)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    image_filename = db.Column(db.String(255)) # Store filename, path built with url_for
    category = db.Column(db.String(50), index=True) # e.g., Tablets, Syrups, Capsules
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f'<Medicine {self.name}>'

# Example Prescription Upload model (Basic)
class Prescription(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id')) # Link to user if logged in
    filename = db.Column(db.String(255), nullable=False) # Store secure filename
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text) # Optional notes from pharmacist

    user = db.relationship('User', backref='prescriptions')

    def __repr__(self):
        return f'<Prescription {self.filename}>'


# TODO: Define other models as needed:
# - Order(id, user_id, order_date, total_amount, status, shipping_address, payment_method, ...)
# - OrderItem(id, order_id, medicine_id, quantity, price_at_purchase)
# - Subscription(id, user_id, plan_name, start_date, end_date, status)
# - CartItem(id, user_id or session_id, medicine_id, quantity)