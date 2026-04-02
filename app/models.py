from . import db

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    heart_rate = db.Column(db.Integer)
    temperature = db.Column(db.Float)
    blood_pressure = db.Column(db.String(50))

    def __repr__(self):
        return f"<Patient {self.name}>"
class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    date = db.Column(db.DateTime)
    notes = db.Column(db.String(200))

    patient = db.relationship('Patient', backref=db.backref('appointments', lazy=True))

    def __repr__(self):
        return f"<Appointment {self.id} for Patient {self.patient_id}>"