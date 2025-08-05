from app import app, db
from models import User

with app.app_context():
    users = User.query.all()
    if users:
        print("Users in database:")
        for user in users:
            print(f"ID: {user.id}, Email: {user.email}, Name: {user.name}")
    else:
        print("No users found in the database.")
