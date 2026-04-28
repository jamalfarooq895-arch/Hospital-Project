import sys
import os
# Add the parent directory to sys.path so 'app' module can be found when running main.py directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from tkinter import ttk
from app.utils.style import *
from app.views.login import LoginView
from app.views.dashboard import DashboardView
from app.views.patient import PatientView
from app.views.doctor import DoctorView
from app.views.appointment import AppointmentView
from app.views.medical_records import MedicalRecordView
from app.views.billing import BillingView

class HospitalApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hospital Management System")
        self.geometry("1000x600")
        self.configure(bg=CONTENT_BG)
        
        self.current_user = None

        # Container for all frames
        self.container = tk.Frame(self, bg=CONTENT_BG)
        self.container.pack(fill="both", expand=True)
        
        self.frames = {}
        
        # Initialize views
        for F in (LoginView, DashboardView, PatientView, DoctorView, 
                  AppointmentView, MedicalRecordView, BillingView):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
            
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.show_frame("LoginView")

    def show_frame(self, page_name):
        """Show a frame for the given page name"""
        frame = self.frames[page_name]
        # Call an update method if the view has one (to refresh data)
        if hasattr(frame, 'refresh_data'):
            frame.refresh_data()
        frame.tkraise()

if __name__ == "__main__":
    app = HospitalApp()
    app.mainloop()
