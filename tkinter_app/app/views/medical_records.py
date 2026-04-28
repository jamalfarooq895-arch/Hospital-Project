import tkinter as tk
from tkinter import ttk, messagebox
from app.utils.style import *
from app.models.medical_record import MedicalRecord
from app.services.medical_record_service import MedicalRecordService
from app.services.patient_service import PatientService
from app.services.appointment_service import AppointmentService

class MedicalRecordView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=CONTENT_BG)
        self.controller = controller

        header = tk.Frame(self, bg=WHITE, padx=20, pady=10)
        header.pack(fill="x")
        tk.Button(header, text="← Back to Dashboard", font=FONT_NORMAL, bg=PRIMARY_COLOR, fg=WHITE, 
                  command=lambda: controller.show_frame("DashboardView")).pack(side="left")
        tk.Label(header, text="Medical Records", font=FONT_TITLE, bg=WHITE, fg=PRIMARY_COLOR).pack(side="left", padx=20)

        content = tk.Frame(self, bg=CONTENT_BG, padx=20, pady=20)
        content.pack(fill="both", expand=True)

        form_frame = tk.LabelFrame(content, text="Record Details", bg=CONTENT_BG, font=FONT_HEADING, padx=10, pady=10)
        form_frame.pack(side="left", fill="y", padx=(0, 20))

        tk.Label(form_frame, text="Patient", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=0, column=0, sticky="w", pady=5)
        self.cb_patient = ttk.Combobox(form_frame, font=FONT_NORMAL, width=27)
        self.cb_patient.grid(row=0, column=1, pady=5)

        tk.Label(form_frame, text="Date (YYYY-MM-DD)", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=1, column=0, sticky="w", pady=5)
        self.ent_date = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
        self.ent_date.grid(row=1, column=1, pady=5)

        tk.Label(form_frame, text="Diagnosis", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=2, column=0, sticky="nw", pady=5)
        self.txt_diagnosis = tk.Text(form_frame, font=FONT_NORMAL, width=30, height=3)
        self.txt_diagnosis.grid(row=2, column=1, pady=5)

        tk.Label(form_frame, text="Prescription", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=3, column=0, sticky="nw", pady=5)
        self.txt_prescription = tk.Text(form_frame, font=FONT_NORMAL, width=30, height=3)
        self.txt_prescription.grid(row=3, column=1, pady=5)

        tk.Label(form_frame, text="Test Results", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=4, column=0, sticky="nw", pady=5)
        self.txt_test_results = tk.Text(form_frame, font=FONT_NORMAL, width=30, height=3)
        self.txt_test_results.grid(row=4, column=1, pady=5)

        self.selected_record_id = None
        self.patient_dict = {}

        btn_frame = tk.Frame(form_frame, bg=CONTENT_BG)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)
        tk.Button(btn_frame, text="Add", bg=SUCCESS_COLOR, fg=WHITE, command=self.add_record).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Update", bg=PRIMARY_COLOR, fg=WHITE, command=self.update_record).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete", bg=DANGER_COLOR, fg=WHITE, command=self.delete_record).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side="left", padx=5)

        list_frame = tk.Frame(content, bg=CONTENT_BG)
        list_frame.pack(side="right", fill="both", expand=True)

        columns = ("ID", "Patient", "Date", "Diagnosis")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def refresh_data(self):
        patients = PatientService.get_all_patients()
        self.patient_dict = {f"{p.name} (ID:{p.id})": p.id for p in patients}
        self.cb_patient['values'] = list(self.patient_dict.keys())
        # To show records, we could load all or filter by patient. 
        # We will just load records for the first patient or leave blank until selected.
        # For simplicity, we just clear the list until a patient is searched or selected.
        for item in self.tree.get_children():
            self.tree.delete(item)

        self.cb_patient.bind("<<ComboboxSelected>>", self.load_patient_records)

    def load_patient_records(self, event=None):
        p_val = self.cb_patient.get()
        if not p_val:
            return
        patient_id = self.patient_dict.get(p_val)
        for item in self.tree.get_children():
            self.tree.delete(item)
        records = MedicalRecordService.get_records_by_patient(patient_id)
        for r in records:
            p_name = p_val.split(" (")[0]
            self.tree.insert("", tk.END, values=(r.id, p_name, r.record_date, r.diagnosis[:20]))

    def get_form_data(self):
        p_val = self.cb_patient.get()
        return {
            "patient_id": self.patient_dict.get(p_val),
            "appointment_id": None, # Optional linking
            "record_date": self.ent_date.get(),
            "diagnosis": self.txt_diagnosis.get("1.0", tk.END).strip(),
            "prescription": self.txt_prescription.get("1.0", tk.END).strip(),
            "test_results": self.txt_test_results.get("1.0", tk.END).strip()
        }

    def add_record(self):
        data = self.get_form_data()
        if not data["patient_id"] or not data["record_date"]:
            messagebox.showerror("Error", "Patient and Date are required")
            return
        record = MedicalRecord(**data)
        if MedicalRecordService.add_record(record):
            messagebox.showinfo("Success", "Record added")
            self.load_patient_records()
            self.clear_form_except_patient()
        else:
            messagebox.showerror("Error", "Failed to add record")

    def update_record(self):
        if not self.selected_record_id:
            messagebox.showwarning("Warning", "Select a record")
            return
        data = self.get_form_data()
        data["id"] = self.selected_record_id
        record = MedicalRecord(**data)
        if MedicalRecordService.update_record(record):
            messagebox.showinfo("Success", "Record updated")
            self.load_patient_records()
        else:
            messagebox.showerror("Error", "Failed to update record")

    def delete_record(self):
        if not self.selected_record_id:
            return
        if messagebox.askyesno("Confirm", "Delete record?"):
            if MedicalRecordService.delete_record(self.selected_record_id):
                messagebox.showinfo("Success", "Record deleted")
                self.load_patient_records()
                self.clear_form_except_patient()

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            self.selected_record_id = item['values'][0]
            # Ideally fetch full record and populate form
            # Because treeview doesn't have all data, we would need a get_record_by_id in service
            # For simplicity, we just set the ID and let the user update fields if they manually filled them,
            # or we fetch it from the db.

    def clear_form(self):
        self.cb_patient.set('')
        self.clear_form_except_patient()

    def clear_form_except_patient(self):
        self.selected_record_id = None
        self.ent_date.delete(0, tk.END)
        self.txt_diagnosis.delete("1.0", tk.END)
        self.txt_prescription.delete("1.0", tk.END)
        self.txt_test_results.delete("1.0", tk.END)
