import os
from datetime import date, datetime
from flask import Flask

from config import config_by_name
from extensions import db, login_manager


def _seed_government_hospital_mysuru(app):
    """Create a small realistic demo dataset for Government Hospital Mysuru."""
    from models import (
        Appointment,
        Department,
        HealthRecord,
        Hospital,
        Patient,
        RecordAttachment,
        Staff,
        User,
    )

    def ensure_seed_attachment_files():
        placeholder_pdf = (
            b"%PDF-1.4\n"
            b"1 0 obj<< /Type /Catalog /Pages 2 0 R>>endobj\n"
            b"2 0 obj<< /Type /Pages /Count 0>>endobj\n"
            b"trailer<< /Root 1 0 R>>\n%%EOF\n"
        )
        for attachment in RecordAttachment.query.all():
            upload_path = os.path.join(app.config["UPLOAD_FOLDER"], attachment.stored_filename)
            if not os.path.exists(upload_path):
                with open(upload_path, "wb") as file_obj:
                    file_obj.write(placeholder_pdf)

    if (
        User.query.count() == 16
        and Department.query.count() == 7
        and Hospital.query.count() == 1
        and Staff.query.count() == 10
        and Patient.query.count() == 5
        and Appointment.query.count() == 6
        and HealthRecord.query.count() == 5
        and RecordAttachment.query.count() == 5
    ):
        ensure_seed_attachment_files()
        return

    def ensure_user(email, role):
        user = User.query.filter_by(email=email).first()
        if user is None:
            user = User(email=email, role=role, is_active=True)
            user.set_password("user@123")
            db.session.add(user)
            db.session.flush()
        else:
            user.role = role
            user.is_active = True
        return user

    def ensure_department(name, description, aliases=None):
        names = [name] + list(aliases or [])
        matching_departments = (
            Department.query
            .filter(Department.name.in_(names))
            .order_by(Department.id)
            .all()
        )
        department = matching_departments[0] if matching_departments else None
        if department is None:
            department = Department(name=name)
            db.session.add(department)
            db.session.flush()
        else:
            for duplicate in matching_departments[1:]:
                Staff.query.filter_by(department_id=duplicate.id).update(
                    {Staff.department_id: department.id}
                )
                db.session.delete(duplicate)
        department.description = description
        department.is_active = True
        department.name = name
        return department

    def remove_legacy_seed_users(emails):
        users = User.query.filter(User.email.in_(emails)).all()
        if not users:
            return

        user_ids = [user.id for user in users]
        staff_ids = [user.staff_profile.id for user in users if user.staff_profile]
        patient_ids = [user.patient_profile.id for user in users if user.patient_profile]

        record_query = HealthRecord.query
        if patient_ids and staff_ids:
            records = record_query.filter(
                (HealthRecord.patient_id.in_(patient_ids)) |
                (HealthRecord.staff_id.in_(staff_ids))
            ).all()
        elif patient_ids:
            records = record_query.filter(HealthRecord.patient_id.in_(patient_ids)).all()
        elif staff_ids:
            records = record_query.filter(HealthRecord.staff_id.in_(staff_ids)).all()
        else:
            records = []

        record_ids = [record.id for record in records]
        if record_ids:
            RecordAttachment.query.filter(
                RecordAttachment.health_record_id.in_(record_ids)
            ).delete(synchronize_session=False)
            HealthRecord.query.filter(
                HealthRecord.id.in_(record_ids)
            ).delete(synchronize_session=False)

        if patient_ids:
            Appointment.query.filter(
                Appointment.patient_id.in_(patient_ids)
            ).delete(synchronize_session=False)
        if staff_ids:
            Appointment.query.filter(
                Appointment.staff_id.in_(staff_ids)
            ).delete(synchronize_session=False)
            Staff.query.filter(Staff.id.in_(staff_ids)).delete(synchronize_session=False)
        if patient_ids:
            Patient.query.filter(Patient.id.in_(patient_ids)).delete(synchronize_session=False)

        User.query.filter(User.id.in_(user_ids)).delete(synchronize_session=False)
        db.session.flush()

    remove_legacy_seed_users(
        [
            "dr.mahesh.hegde@govtmysuruhospital.example",
            "dr.ayesha.fathima@govtmysuruhospital.example",
            "nurse.nandini@govtmysuruhospital.example",
            "lab.prakash@govtmysuruhospital.example",
            "ramesh.kumar@govtmysuruhospital.example",
            "meena.shivanna@govtmysuruhospital.example",
            "farhan.ali@govtmysuruhospital.example",
            "lakshmi.narayana@govtmysuruhospital.example",
        ]
    )

    ensure_user("admin@example.com", "admin")

    hospital = Hospital.query.filter_by(name="Government Hospital Mysuru").first()
    if hospital is None:
        hospital = Hospital.query.filter_by(name="City General Hospital").first()
    if hospital is None:
        hospital = Hospital(name="Government Hospital Mysuru")
        db.session.add(hospital)
        db.session.flush()
    hospital.name = "Government Hospital Mysuru"
    hospital.address = "Irwin Road, next to Railway Station, Mysuru, Karnataka 570001"
    hospital.phone = "0821-2520512"
    hospital.is_active = True

    departments = {
        "General Medicine": ensure_department(
            "General Medicine",
            "Adult outpatient care, fever clinic, chronic disease follow-up, and ward admissions.",
        ),
        "Paediatrics": ensure_department(
            "Paediatrics",
            "Child health services, immunisation review, nutrition counselling, and paediatric OPD.",
        ),
        "Orthopaedics": ensure_department(
            "Orthopaedics",
            "Fracture care, joint pain evaluation, trauma follow-up, and rehabilitation referrals.",
        ),
        "Dental": ensure_department(
            "Dental",
            "Dental OPD services, oral health screening, tooth pain evaluation, and minor dental procedures.",
        ),
        "Dermatology": ensure_department(
            "Dermatology",
            "Skin, hair, and allergy consultations with outpatient dermatology follow-up.",
            aliases=("Derma",),
        ),
        "Obstetrics and Gynaecology": ensure_department(
            "Obstetrics and Gynaecology",
            "Antenatal care, maternity services, gynaecology OPD, and women's health support.",
        ),
        "Emergency and Diagnostics": ensure_department(
            "Emergency and Diagnostics",
            "Emergency triage, casualty support, sample collection, and routine diagnostics.",
        ),
    }

    staff_rows = [
        {
            "email": "staff@example.com",
            "name": "Dr. Sangeetha",
            "designation": "Senior Physician",
            "staff_type": "doctor",
            "department": "General Medicine",
        },
        {
            "email": "dr.shanthi@hospital.com",
            "name": "Dr. Shanthi",
            "designation": "Dermatologist",
            "staff_type": "doctor",
            "department": "Dermatology",
        },
        {
            "email": "dr.asha@hospital.com",
            "name": "Dr. Asha",
            "designation": "OPD Doctor",
            "staff_type": "doctor",
            "department": "General Medicine",
        },
        {
            "email": "dr.manjunath@hospital.com",
            "name": "Dr. Manjunath",
            "designation": "Orthopaedic Surgeon",
            "staff_type": "doctor",
            "department": "Orthopaedics",
        },
        {
            "email": "dr.bhavya@hospital.com",
            "name": "Dr. Bhavya",
            "designation": "Dental Surgeon",
            "staff_type": "doctor",
            "department": "Dental",
        },
        {
            "email": "dr.purushotham@hospital.com",
            "name": "Dr. Purushotham",
            "designation": "Paediatrician",
            "staff_type": "doctor",
            "department": "Paediatrics",
        },
        {
            "email": "dr.murali@hospital.com",
            "name": "Dr. Murali",
            "designation": "Emergency Physician",
            "staff_type": "doctor",
            "department": "Emergency and Diagnostics",
        },
        {
            "email": "dr.lakshmi@hospital.com",
            "name": "Dr. Lakshmi",
            "designation": "Gynaecology",
            "staff_type": "doctor",
            "department": "Obstetrics and Gynaecology",
        },
        {
            "email": "nurse.nandini@hospital.com",
            "name": "Nandini C.",
            "designation": "Staff Nurse",
            "staff_type": "nurse",
            "department": "Emergency and Diagnostics",
        },
        {
            "email": "lab.lokesh@hospital.com",
            "name": "Lokesh M.",
            "designation": "Lab Technician",
            "staff_type": "lab_technician",
            "department": "Emergency and Diagnostics",
        },
    ]

    staff_by_email = {}
    for row in staff_rows:
        user = ensure_user(row["email"], "staff")
        staff = Staff.query.filter_by(user_id=user.id).first()
        if staff is None:
            staff = Staff(
                user_id=user.id,
                name=row["name"],
                designation=row["designation"],
                staff_type=row["staff_type"],
                department_id=departments[row["department"]].id,
                hospital_id=hospital.id,
                is_active=True,
            )
            db.session.add(staff)
            db.session.flush()
        staff.name = row["name"]
        staff.designation = row["designation"]
        staff.staff_type = row["staff_type"]
        staff.department_id = departments[row["department"]].id
        staff.hospital_id = hospital.id
        staff.is_active = True
        staff_by_email[row["email"]] = staff

    patient_rows = [
        {
            "email": "patient@example.com",
            "name": "Ananya",
            "phone": "9876543201",
            "date_of_birth": date(2000, 1, 1),
            "address": "No. 14, Vani Vilas Road, Lakshmipuram, Mysuru",
        },
        {
            "email": "yogesh@example.com",
            "name": "Yogesh H M",
            "phone": "9876543202",
            "date_of_birth": date(2005, 8, 15),
            "address": "447, KRS Road, Hootagalli, Mysuru",
        },
        {
            "email": "surya@example.com",
            "name": "Surya",
            "phone": "9876543203",
            "date_of_birth": date(2009, 9, 29),
            "address": "4th Cross, Kaveri Badavane, Mysuru",
        },
        {
            "email": "krupa@example.com",
            "name": "Krupa",
            "phone": "9876543204",
            "date_of_birth": date(2010, 1, 17),
            "address": "5th Cross, KHB colony, Mysuru",
        },
        {
            "email": "chiru@example.com",
            "name": "Chiranth P",
            "phone": "9876543205",
            "date_of_birth": date(2015, 3, 21),
            "address": "4th stage, Vijaynagara, Mysuru",
        },
    ]

    patient_by_email = {}
    for row in patient_rows:
        user = ensure_user(row["email"], "patient")
        patient = Patient.query.filter_by(user_id=user.id).first()
        if patient is None:
            patient = Patient(
                user_id=user.id,
                name=row["name"],
                phone=row["phone"],
                date_of_birth=row["date_of_birth"],
                address=row["address"],
            )
            db.session.add(patient)
            db.session.flush()
        patient.name = row["name"]
        patient.phone = row["phone"]
        patient.date_of_birth = row["date_of_birth"]
        patient.address = row["address"]
        patient_by_email[row["email"]] = patient

    db.session.flush()

    appointment_rows = [
        ("patient@example.com", "staff@example.com", datetime(2026, 5, 20, 10, 30), "scheduled", "General medicine OPD review for fever and fatigue."),
        ("yogesh@example.com", "dr.shanthi@hospital.com", datetime(2026, 5, 21, 14, 0), "scheduled", "Derma follow-up for recurring skin rash."),
        ("yogesh@example.com", "dr.manjunath@hospital.com", datetime(2026, 5, 21, 14, 0), "scheduled", "Orthopaedic review after ankle sprain."),
        ("surya@example.com", "dr.shanthi@hospital.com", datetime(2026, 5, 21, 14, 0), "scheduled", "Derma follow-up for recurring skin rash."),
        ("krupa@example.com", "dr.bhavya@hospital.com", datetime(2026, 5, 22, 9, 15), "scheduled", "Dental consultation for tooth pain and oral screening."),
        ("chiru@example.com", "dr.purushotham@hospital.com", datetime(2026, 5, 17, 15, 30), "cancelled", "Paediatric review appointment cancelled by patient family."),
    ]
    seed_patient_ids = [patient.id for patient in patient_by_email.values()]
    seed_appointment_dates = sorted(
        {row[2] for row in appointment_rows} |
        {datetime(2026, 5, 16, 11, 0)}
    )
    Appointment.query.filter(
        Appointment.patient_id.in_(seed_patient_ids),
        Appointment.appointment_date.in_(seed_appointment_dates),
    ).delete(synchronize_session=False)
    db.session.flush()

    for patient_email, staff_email, appointment_date, status, notes in appointment_rows:
        patient = patient_by_email[patient_email]
        staff = staff_by_email[staff_email]
        appointment = Appointment(
            patient_id=patient.id,
            staff_id=staff.id,
            hospital_id=hospital.id,
            appointment_date=appointment_date,
        )
        appointment.status = status
        appointment.notes = notes
        db.session.add(appointment)

    health_record_rows = [
        ("patient@example.com", "staff@example.com", date(2026, 5, 10), "Viral fever with mild dehydration", "Paracetamol 500mg as needed, ORS, rest, follow-up if fever persists.", "Vitals stable; advised hydration and return precautions."),
        ("yogesh@example.com", "dr.shanthi@hospital.com", date(2026, 5, 11), "Allergic dermatitis", "Cetirizine at night for 5 days and calamine lotion twice daily.", "Avoid suspected soap trigger; review after one week."),
        ("krupa@example.com", "dr.asha@hospital.com", date(2026, 5, 12), "Dental caries with gum irritation", "Chlorhexidine mouth rinse and dental filling appointment advised.", "Oral hygiene counselling completed."),
        ("yogesh@example.com", "dr.manjunath@hospital.com", date(2026, 5, 13), "Left ankle sprain", "Crepe bandage, ice compression, and ibuprofen after food for 3 days.", "No fracture signs; physiotherapy if pain persists."),
        ("chiru@example.com", "dr.purushotham@hospital.com", date(2026, 5, 14), "Upper respiratory tract infection", "Steam inhalation, saline drops, and cetirizine syrup at night for 3 days.", "No respiratory distress observed."),
    ]
    seed_visit_dates = sorted({row[2] for row in health_record_rows})
    old_record_ids = [
        row[0]
        for row in db.session.query(HealthRecord.id).filter(
            HealthRecord.patient_id.in_(seed_patient_ids),
            HealthRecord.visit_date.in_(seed_visit_dates),
        ).all()
    ]
    if old_record_ids:
        RecordAttachment.query.filter(
            RecordAttachment.health_record_id.in_(old_record_ids)
        ).delete(synchronize_session=False)
        HealthRecord.query.filter(
            HealthRecord.id.in_(old_record_ids)
        ).delete(synchronize_session=False)
        db.session.flush()

    records = []
    for patient_email, staff_email, visit_date, diagnosis, prescription, notes in health_record_rows:
        patient = patient_by_email[patient_email]
        staff = staff_by_email[staff_email]
        record = HealthRecord(
            patient_id=patient.id,
            staff_id=staff.id,
            visit_date=visit_date,
        )
        record.diagnosis = diagnosis
        record.prescription = prescription
        record.notes = notes
        db.session.add(record)
        db.session.flush()
        records.append(record)

    db.session.flush()

    placeholder_pdf = (
        b"%PDF-1.4\n"
        b"1 0 obj<< /Type /Catalog /Pages 2 0 R>>endobj\n"
        b"2 0 obj<< /Type /Pages /Count 0>>endobj\n"
        b"trailer<< /Root 1 0 R>>\n%%EOF\n"
    )
    for index, record in enumerate(records, start=1):
        stored_filename = f"sample-ghm-record-{index:02d}.pdf"
        attachment = RecordAttachment.query.filter_by(stored_filename=stored_filename).first()
        if attachment is None:
            attachment = RecordAttachment(
                health_record_id=record.id,
                stored_filename=stored_filename,
            )
            db.session.add(attachment)
        attachment.health_record_id = record.id
        attachment.original_filename = f"government-hospital-mysuru-record-{index:02d}.pdf"
        attachment.content_type = "application/pdf"

        upload_path = os.path.join(app.config["UPLOAD_FOLDER"], stored_filename)
        if not os.path.exists(upload_path):
            with open(upload_path, "wb") as file_obj:
                file_obj.write(placeholder_pdf)

    db.session.commit()


def create_app(config_name=None):
    config_name = config_name or os.environ.get("FLASK_ENV", "development")
    instance_path = os.path.join(os.path.dirname(__file__), "instance")
    app = Flask(__name__, instance_path=instance_path)
    app.config.from_object(config_by_name[config_name])
    app.config["UPLOAD_FOLDER"] = os.path.join(app.instance_path, "uploads")
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    # CSRF (Flask-WTF)
    from flask_wtf.csrf import CSRFProtect
    csrf = CSRFProtect(app)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page."
    login_manager.login_message_category = "info"
    from models import User

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register blueprints
    from routes.auth_routes import auth_bp
    from routes.admin_routes import admin_bp
    from routes.staff_routes import staff_bp
    from routes.patient_routes import patient_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(staff_bp, url_prefix="/staff")
    app.register_blueprint(patient_bp, url_prefix="/patient")

    @app.route("/")
    def index():
        from flask import redirect, url_for
        from flask_login import current_user
        if current_user.is_authenticated:
            if current_user.is_admin():
                return redirect(url_for("admin.dashboard"))
            if current_user.is_staff():
                return redirect(url_for("staff.dashboard"))
            if current_user.is_patient():
                return redirect(url_for("patient.dashboard"))
            return redirect(url_for("auth.login"))
        return redirect(url_for("auth.login"))

    from utils.helpers import format_appointment_status
    app.jinja_env.filters["format_status"] = format_appointment_status

    from routes import register_error_handlers
    register_error_handlers(app)

    with app.app_context():
        db.create_all()
        _seed_government_hospital_mysuru(app)

    return app
