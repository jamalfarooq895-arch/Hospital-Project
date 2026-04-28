import tkinter as tk
from tkinter import ttk
from app.utils.style import *
from app.services.patient_service import PatientService
from app.services.doctor_service import DoctorService
from app.services.appointment_service import AppointmentService

class DashboardView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=CONTENT_BG)
        self.controller = controller

        # Sidebar
        sidebar = tk.Frame(self, bg=SIDEBAR_BG, width=200)
        sidebar.pack(side="left", fill="y")

        tk.Label(sidebar, text="HMS Admin", font=FONT_TITLE, bg=SIDEBAR_BG, fg=WHITE).pack(pady=20)

        nav_buttons = [
            ("Dashboard", "DashboardView"),
            ("Patients", "PatientView"),
            ("Doctors", "DoctorView"),
            ("Appointments", "AppointmentView"),
            ("Medical Records", "MedicalRecordView"),
            ("Billing", "BillingView"),
            ("Logout", "LoginView")
        ]

        for text, frame_name in nav_buttons:
            btn = tk.Button(sidebar, text=text, font=FONT_NORMAL, bg=SIDEBAR_BG, fg=WHITE, relief="flat",
                            activebackground=PRIMARY_COLOR, activeforeground=WHITE, anchor="w", padx=20,
                            command=lambda f=frame_name: self.navigate(f))
            btn.pack(fill="x", pady=5)

        # Main Content
        self.main_content = tk.Frame(self, bg=CONTENT_BG, padx=20, pady=20)
        self.main_content.pack(side="right", fill="both", expand=True)

        tk.Label(self.main_content, text="Dashboard Overview", font=FONT_TITLE, bg=CONTENT_BG).pack(anchor="w", pady=(0,20))

        # Stats Cards Frame
        self.cards_frame = tk.Frame(self.main_content, bg=CONTENT_BG)
        self.cards_frame.pack(fill="x")
        
        self.lbl_patients = self.create_card(self.cards_frame, "Total Patients", "0", 0)
        self.lbl_doctors = self.create_card(self.cards_frame, "Total Doctors", "0", 1)
        self.lbl_appointments = self.create_card(self.cards_frame, "Appointments Today", "0", 2)

    def create_card(self, parent, title, value, col):
        card = tk.Frame(parent, bg=WHITE, padx=20, pady=20, relief="ridge", borderwidth=1)
        card.grid(row=0, column=col, padx=10, sticky="nsew")
        parent.grid_columnconfigure(col, weight=1)
        
        tk.Label(card, text=title, font=FONT_NORMAL, bg=WHITE, fg=TEXT_COLOR).pack()
        lbl_val = tk.Label(card, text=value, font=FONT_TITLE, bg=WHITE, fg=PRIMARY_COLOR)
        lbl_val.pack()
        return lbl_val

    def navigate(self, frame_name):
        if frame_name == "LoginView":
            self.controller.current_user = None
        self.controller.show_frame(frame_name)

    def refresh_data(self):
        # Update dashboard statistics
        patients = PatientService.get_all_patients()
        doctors = DoctorService.get_all_doctors()
        appointments = AppointmentService.get_all_appointments() # In a real app, filter by today
        
        self.lbl_patients.config(text=str(len(patients)))
        self.lbl_doctors.config(text=str(len(doctors)))
        self.lbl_appointments.config(text=str(len(appointments)))
