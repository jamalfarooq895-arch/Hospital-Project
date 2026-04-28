import tkinter as tk
from tkinter import ttk, messagebox
from app.utils.style import *
from app.models.appointment import Appointment
from app.services.appointment_service import AppointmentService
from app.services.patient_service import PatientService
from app.services.doctor_service import DoctorService

class AppointmentView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=CONTENT_BG)
        self.controller = controller

        header = tk.Frame(self, bg=WHITE, padx=20, pady=10)
        header.pack(fill="x")
        tk.Button(header, text="← Back to Dashboard", font=FONT_NORMAL, bg=PRIMARY_COLOR, fg=WHITE, 
                  command=lambda: controller.show_frame("DashboardView")).pack(side="left")
        tk.Label(header, text="Appointments", font=FONT_TITLE, bg=WHITE, fg=PRIMARY_COLOR).pack(side="left", padx=20)

        content = tk.Frame(self, bg=CONTENT_BG, padx=20, pady=20)
        content.pack(fill="both", expand=True)

        form_frame = tk.LabelFrame(content, text="Book Appointment", bg=CONTENT_BG, font=FONT_HEADING, padx=10, pady=10)
        form_frame.pack(side="left", fill="y", padx=(0, 20))

        tk.Label(form_frame, text="Patient", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=0, column=0, sticky="w", pady=5)
        self.cb_patient = ttk.Combobox(form_frame, font=FONT_NORMAL, width=27)
        self.cb_patient.grid(row=0, column=1, pady=5)

        tk.Label(form_frame, text="Doctor", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=1, column=0, sticky="w", pady=5)
        self.cb_doctor = ttk.Combobox(form_frame, font=FONT_NORMAL, width=27)
        self.cb_doctor.grid(row=1, column=1, pady=5)

        tk.Label(form_frame, text="Date (YYYY-MM-DD)", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=2, column=0, sticky="w", pady=5)
        self.ent_date = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
        self.ent_date.grid(row=2, column=1, pady=5)

        tk.Label(form_frame, text="Time Slot", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=3, column=0, sticky="w", pady=5)
        self.ent_time = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
        self.ent_time.grid(row=3, column=1, pady=5)

        btn_frame = tk.Frame(form_frame, bg=CONTENT_BG)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=20)
        tk.Button(btn_frame, text="Book", bg=SUCCESS_COLOR, fg=WHITE, command=self.book_appointment).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Cancel Appt", bg=DANGER_COLOR, fg=WHITE, command=self.cancel_appointment).pack(side="left", padx=5)

        list_frame = tk.Frame(content, bg=CONTENT_BG)
        list_frame.pack(side="right", fill="both", expand=True)

        columns = ("ID", "Patient", "Doctor", "Date", "Time", "Status")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.patient_dict = {}
        self.doctor_dict = {}
        self.selected_appointment_id = None

    def refresh_data(self):
        patients = PatientService.get_all_patients()
        self.patient_dict = {f"{p.name} (ID:{p.id})": p.id for p in patients}
        self.cb_patient['values'] = list(self.patient_dict.keys())

        doctors = DoctorService.get_all_doctors()
        self.doctor_dict = {f"{d.name} (ID:{d.id})": d.id for d in doctors}
        self.cb_doctor['values'] = list(self.doctor_dict.keys())

        for item in self.tree.get_children():
            self.tree.delete(item)
        appointments = AppointmentService.get_all_appointments()
        for a in appointments:
            p_name = next((p.name for p in patients if p.id == a.patient_id), "Unknown")
            d_name = next((d.name for d in doctors if d.id == a.doctor_id), "Unknown")
            self.tree.insert("", tk.END, values=(a.id, p_name, d_name, a.appointment_date, a.time_slot, a.status))

    def book_appointment(self):
        p_val = self.cb_patient.get()
        d_val = self.cb_doctor.get()
        
        if not p_val or not d_val or not self.ent_date.get():
            messagebox.showerror("Error", "Please fill required fields")
            return

        patient_id = self.patient_dict.get(p_val)
        doctor_id = self.doctor_dict.get(d_val)

        appt = Appointment(patient_id=patient_id, doctor_id=doctor_id, 
                           appointment_date=self.ent_date.get(), time_slot=self.ent_time.get())
        if AppointmentService.add_appointment(appt):
            messagebox.showinfo("Success", "Appointment booked")
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to book appointment")

    def cancel_appointment(self):
        if not self.selected_appointment_id:
            messagebox.showwarning("Warning", "Select an appointment")
            return
        if AppointmentService.update_appointment_status(self.selected_appointment_id, 'Cancelled'):
            messagebox.showinfo("Success", "Appointment cancelled")
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to cancel")

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            self.selected_appointment_id = item['values'][0]
