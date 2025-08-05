from flask import Flask, render_template, request, redirect, url_for, flash
from flask_cors import CORS
from flask_migrate import Migrate
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash, generate_password_hash
import requests
import os

from models import db, User, Medicine, Prescription

# App setup
app = Flask(__name__, instance_relative_config=True)
app.secret_key = os.getenv('SECRET_KEY', 'your_secret_key_here')  # Needed for session management and flash messages

db_path = os.path.join(app.instance_path, 'sql.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

# Flask-Login setup
login_manager = LoginManager()
login_manager.login_view = 'login'  # Redirect to login page if login required
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Existing routes...

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        dob = request.form.get("dob")
        from datetime import datetime
        if dob:
            try:
                dob = datetime.strptime(dob, "%Y-%m-%d").date()
            except ValueError:
                flash("Invalid date format for Date of Birth. Use YYYY-MM-DD.", "danger")
                return render_template("register.html")
        address = request.form.get("address")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return render_template("register.html")

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered. Please login.", "warning")
            return redirect(url_for("login"))

        password_hash = generate_password_hash(password)
        new_user = User(
            name=name,
            email=email,
            phone=phone,
            dob=dob if dob else None,
            address=address,
            
            password_hash=password_hash
        )
        db.session.add(new_user)
        db.session.commit()
        flash("Registration successful. Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash("Logged in successfully.", "success")
            next_page = request.args.get('next')
            return redirect(next_page or url_for('/'))
        else:
            flash("Invalid email or password.", "danger")
            return render_template("login.html")

    # GET request
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for('home'))

@app.route("/profile")
@login_required
def profile():
    return render_template("profile.html", user=current_user)

# ... other existing routes ...

# Keep your existing code for symptom checker, medicines, etc.

@app.route("/medicines")
def medicines():
    return render_template("medicines.html")

@app.route("/cart")
def cart():
    return render_template("cart.html")

@app.route("/checkout")
def checkout():
    return render_template("checkout.html")

@app.route("/order-success")
def order_success():
    return render_template("order-success.html")

@app.route("/subscription")
def subscription():
    return render_template("Subscription.html")

@app.route("/emergency-locator")
def emergency_locator():
    return render_template("emergency-locator.html")

@app.route("/symptom-checker")
def symptom_checker():
    return render_template("symptom-checker.html")

@app.route("/track-order")
def track_order():
    return render_template("track-order.html")

@app.route("/prescription-recommendation")
def prescription_recommendation():
    return render_template("prescription-recommendation.html")


@app.route("/Health-tips")
def Health_tips():
    return render_template("Health-tips.html")

@app.route("/tablets")
def tablets():
    return render_template("tablets.html")

@app.route("/capsules")
def capsules():
    return render_template("capsules.html")

@app.route("/aspirin")
def aspirin():
    return render_template("aspirin.html")

@app.route("/pain-relief")
def pain_relief():
    return render_template("pain-relief.html")

@app.route("/antibiotic")
def antibiotic():
    return render_template("antibiotic.html")

@app.route("/syrups")
def syrups():
    return render_template("syrups.html")

@app.route("/injections")
def injections():
    return render_template("injections.html")

@app.route("/About")
def about():
    return render_template("About.html")

@app.route("/product-details")
def product_details():
    return render_template("product-details.html")

@app.route("/upload-prescription")
def upload_prescription():
    return render_template("upload-prescription.html")

if __name__ == "__main__":
    app.run(debug=True)
