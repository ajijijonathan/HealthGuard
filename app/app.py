from flask import Blueprint, render_template, request, redirect
from flask_login import login_required
from .models import Patient
from . import db

app_routes = Blueprint('app_routes', __name__)

@app_routes.route("/")
def home():
    return render_template("index.html")

@app_routes.route("/dashboard")
@login_required
def dashboard():
    patients = Patient.query.all()
    return render_template("dashboard.html", patients=patients)

@app_routes.route("/add_patient", methods=["POST"])
@login_required
def add_patient():
    name = request.form.get("name")
    age = request.form.get("age")
    hr = request.form.get("heart_rate")
    temp = request.form.get("temperature")
    bp = request.form.get("blood_pressure")

    patient = Patient(name=name, age=age, heart_rate=hr, temperature=temp, blood_pressure=bp)
    db.session.add(patient)
    db.session.commit()

    return redirect("/dashboard")
