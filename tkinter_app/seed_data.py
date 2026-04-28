import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.utils.db import DBConnection
from app.services.auth import AuthService

def seed_database():
    try:
        conn = DBConnection.get_connection()
        if not conn:
            print("Failed to connect to database.")
            return

        cursor = conn.cursor()

        # 1. Departments
        departments = [
            ("Cardiology", "Heart and cardiovascular system"),
            ("Neurology", "Brain and nervous system"),
            ("Orthopedics", "Bones and joints"),
            ("Pediatrics", "Children and infants"),
            ("General Medicine", "General health and wellness")
        ]
        for d in departments:
            # Check if exists
            cursor.execute("SELECT id FROM departments WHERE name = ?", (d[0],))
            if not cursor.fetchone():
                cursor.execute("INSERT INTO departments (name, description) VALUES (?, ?)", d)
        
        conn.commit()

        # 2. Users (Doctors & Receptionists)
        users_data = [
            ("dr_smith", "doc123", "Doctor"),
            ("dr_jones", "doc123", "Doctor"),
            ("dr_lee", "doc123", "Doctor"),
            ("dr_patel", "doc123", "Doctor"),
            ("rec_sarah", "rec123", "Receptionist")
        ]
        user_ids = {}
        for u in users_data:
            cursor.execute("SELECT id FROM users WHERE username = ?", (u[0],))
            row = cursor.fetchone()
            if not row:
                hashed = AuthService.hash_password(u[1])
                cursor.execute("INSERT INTO users (username, password_hash, role) OUTPUT INSERTED.id VALUES (?, ?, ?)", (u[0], hashed, u[2]))
                new_id = cursor.fetchone()[0]
                user_ids[u[0]] = new_id
            else:
                user_ids[u[0]] = row[0]
        conn.commit()

        # Get Department IDs
        cursor.execute("SELECT id, name FROM departments")
        dep_map = {row[1]: row[0] for row in cursor.fetchall()}

        # 3. Doctors
        doctors_data = [
            (user_ids.get("dr_smith"), "Dr. John Smith", "Cardiologist", "555-0101", "smith@hms.com", dep_map.get("Cardiology"), "Mon, Wed, Fri", "09:00 AM - 02:00 PM"),
            (user_ids.get("dr_jones"), "Dr. Sarah Jones", "Neurologist", "555-0102", "jones@hms.com", dep_map.get("Neurology"), "Tue, Thu", "10:00 AM - 04:00 PM"),
            (user_ids.get("dr_lee"), "Dr. Michael Lee", "Orthopedic Surgeon", "555-0103", "lee@hms.com", dep_map.get("Orthopedics"), "Mon, Tue, Wed", "08:00 AM - 01:00 PM"),
            (user_ids.get("dr_patel"), "Dr. Priya Patel", "Pediatrician", "555-0104", "patel@hms.com", dep_map.get("Pediatrics"), "Wed, Thu, Fri", "11:00 AM - 05:00 PM")
        ]
        doc_ids = []
        for d in doctors_data:
            cursor.execute("SELECT id FROM doctors WHERE name = ?", (d[1],))
            row = cursor.fetchone()
            if not row:
                cursor.execute("INSERT INTO doctors (user_id, name, specialization, phone, email, department_id, available_days, timings) OUTPUT INSERTED.id VALUES (?, ?, ?, ?, ?, ?, ?, ?)", d)
                doc_ids.append(cursor.fetchone()[0])
            else:
                doc_ids.append(row[0])
        conn.commit()

        # 4. Patients
        patients_data = [
            ("Alice Brown", 45, "Female", "12345-6789012-1", "555-1001", "O+", "123 Maple St", "555-9001"),
            ("Bob White", 32, "Male", "12345-6789012-2", "555-1002", "A+", "456 Oak St", "555-9002"),
            ("Charlie Green", 12, "Male", "12345-6789012-3", "555-1003", "B-", "789 Pine St", "555-9003"),
            ("Diana Black", 28, "Female", "12345-6789012-4", "555-1004", "AB+", "321 Elm St", "555-9004"),
            ("Evan Grey", 60, "Male", "12345-6789012-5", "555-1005", "O-", "654 Ash St", "555-9005")
        ]
        pat_ids = []
        for p in patients_data:
            cursor.execute("SELECT id FROM patients WHERE cnic = ?", (p[3],))
            row = cursor.fetchone()
            if not row:
                cursor.execute("INSERT INTO patients (name, age, gender, cnic, phone, blood_group, address, emergency_contact) OUTPUT INSERTED.id VALUES (?, ?, ?, ?, ?, ?, ?, ?)", p)
                pat_ids.append(cursor.fetchone()[0])
            else:
                pat_ids.append(row[0])
        conn.commit()

        # 5. Appointments
        appointments_data = [
            (pat_ids[0], doc_ids[0], "2023-11-01", "09:30 AM", "Completed", "Routine checkup"),
            (pat_ids[1], doc_ids[1], "2023-11-05", "10:15 AM", "Completed", "Headaches"),
            (pat_ids[2], doc_ids[3], "2023-11-10", "11:00 AM", "Scheduled", "Vaccination"),
            (pat_ids[3], doc_ids[2], "2023-11-15", "08:45 AM", "Scheduled", "Knee pain"),
            (pat_ids[4], doc_ids[0], "2023-11-20", "01:00 PM", "Cancelled", "Patient out of town")
        ]
        apt_ids = []
        for a in appointments_data:
            # Simplistic check
            cursor.execute("SELECT id FROM appointments WHERE patient_id = ? AND doctor_id = ? AND appointment_date = ?", (a[0], a[1], a[2]))
            row = cursor.fetchone()
            if not row:
                cursor.execute("INSERT INTO appointments (patient_id, doctor_id, appointment_date, time_slot, status, notes) OUTPUT INSERTED.id VALUES (?, ?, ?, ?, ?, ?)", a)
                apt_ids.append(cursor.fetchone()[0])
            else:
                apt_ids.append(row[0])
        conn.commit()

        # 6. Medical Records
        records_data = [
            (pat_ids[0], apt_ids[0], "Mild Hypertension", "Lisinopril 10mg daily", "ECG Normal", "2023-11-01"),
            (pat_ids[1], apt_ids[1], "Migraine", "Sumatriptan 50mg PRN", "MRI Clear", "2023-11-05"),
            (pat_ids[2], None, "Healthy", "None", "None", "2023-05-15"),
            (pat_ids[3], None, "Sprained Ankle", "Rest, Ice, Ibuprofen", "X-Ray Negative", "2023-08-20")
        ]
        for r in records_data:
            cursor.execute("SELECT id FROM medical_records WHERE patient_id = ? AND CAST(diagnosis AS VARCHAR(MAX)) = ?", (r[0], r[2]))
            if not cursor.fetchone():
                cursor.execute("INSERT INTO medical_records (patient_id, appointment_id, diagnosis, prescription, test_results, record_date) VALUES (?, ?, ?, ?, ?, ?)", r)
        conn.commit()

        # 7. Billing
        billing_data = [
            (pat_ids[0], apt_ids[0], 50.00, 15.00, 100.00, 165.00, "Paid", "2023-11-01"),
            (pat_ids[1], apt_ids[1], 75.00, 0.00, 500.00, 575.00, "Paid", "2023-11-05"),
            (pat_ids[2], apt_ids[2], 40.00, 25.00, 0.00, 65.00, "Unpaid", "2023-11-10"),
            (pat_ids[3], apt_ids[3], 60.00, 10.00, 80.00, 150.00, "Unpaid", "2023-11-15")
        ]
        for b in billing_data:
            cursor.execute("SELECT id FROM billing WHERE patient_id = ? AND bill_date = ?", (b[0], b[7]))
            if not cursor.fetchone():
                cursor.execute("INSERT INTO billing (patient_id, appointment_id, consultation_fee, medicine_charges, test_charges, total_amount, status, bill_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", b)
        conn.commit()

        print("Sample data successfully seeded into all tables!")

    except Exception as e:
        print(f"Error seeding data: {e}")

if __name__ == "__main__":
    seed_database()
