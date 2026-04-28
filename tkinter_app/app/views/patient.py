import tkinter as tk
from tkinter import ttk, messagebox
from app.utils.style import *
from app.models.patient import Patient
from app.services.patient_service import PatientService

class PatientView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=CONTENT_BG)
        self.controller = controller

        # Header
        header = tk.Frame(self, bg=WHITE, padx=20, pady=10)
        header.pack(fill="x")
        
        tk.Button(header, text="← Back to Dashboard", font=FONT_NORMAL, bg=PRIMARY_COLOR, fg=WHITE, 
                  command=lambda: controller.show_frame("DashboardView")).pack(side="left")
        tk.Label(header, text="Patient Management", font=FONT_TITLE, bg=WHITE, fg=PRIMARY_COLOR).pack(side="left", padx=20)

        # Main Content area (split left form, right list)
        content = tk.Frame(self, bg=CONTENT_BG, padx=20, pady=20)
        content.pack(fill="both", expand=True)

        # Form Frame
        form_frame = tk.LabelFrame(content, text="Patient Details", bg=CONTENT_BG, font=FONT_HEADING, padx=10, pady=10)
        form_frame.pack(side="left", fill="y", padx=(0, 20))

        self.entries = {}
        fields = [("Name", "name"), ("Age", "age"), ("Gender", "gender"), 
                  ("CNIC", "cnic"), ("Phone", "phone"), ("Blood Group", "blood_group"), 
                  ("Address", "address"), ("Emergency Contact", "emergency_contact")]
        
        for i, (label, field) in enumerate(fields):
            tk.Label(form_frame, text=label, bg=CONTENT_BG, font=FONT_NORMAL).grid(row=i, column=0, sticky="w", pady=5)
            if field == "gender":
                ent = ttk.Combobox(form_frame, values=["Male", "Female", "Other"], font=FONT_NORMAL, width=27)
            else:
                ent = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
            ent.grid(row=i, column=1, pady=5)
            self.entries[field] = ent

        self.selected_patient_id = None

        btn_frame = tk.Frame(form_frame, bg=CONTENT_BG)
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Add", bg=SUCCESS_COLOR, fg=WHITE, command=self.add_patient).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Update", bg=PRIMARY_COLOR, fg=WHITE, command=self.update_patient).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete", bg=DANGER_COLOR, fg=WHITE, command=self.delete_patient).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side="left", padx=5)

        # List Frame
        list_frame = tk.Frame(content, bg=CONTENT_BG)
        list_frame.pack(side="right", fill="both", expand=True)

        search_frame = tk.Frame(list_frame, bg=CONTENT_BG)
        search_frame.pack(fill="x", pady=(0, 10))
        tk.Label(search_frame, text="Search (Name/CNIC):", bg=CONTENT_BG).pack(side="left")
        self.ent_search = ttk.Entry(search_frame, font=FONT_NORMAL)
        self.ent_search.pack(side="left", padx=10, fill="x", expand=True)
        tk.Button(search_frame, text="Search", bg=PRIMARY_COLOR, fg=WHITE, command=self.search).pack(side="left")
        tk.Button(search_frame, text="Refresh", command=self.refresh_data).pack(side="left", padx=5)

        columns = ("ID", "Name", "Age", "Gender", "Phone")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def refresh_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        patients = PatientService.get_all_patients()
        for p in patients:
            self.tree.insert("", tk.END, values=(p.id, p.name, p.age, p.gender, p.phone))

    def search(self):
        term = self.ent_search.get()
        if not term:
            self.refresh_data()
            return
        for item in self.tree.get_children():
            self.tree.delete(item)
        patients = PatientService.search_patients(term)
        for p in patients:
            self.tree.insert("", tk.END, values=(p.id, p.name, p.age, p.gender, p.phone))

    def get_form_data(self):
        return {
            "name": self.entries["name"].get(),
            "age": self.entries["age"].get() or 0,
            "gender": self.entries["gender"].get(),
            "cnic": self.entries["cnic"].get(),
            "phone": self.entries["phone"].get(),
            "blood_group": self.entries["blood_group"].get(),
            "address": self.entries["address"].get(),
            "emergency_contact": self.entries["emergency_contact"].get()
        }

    def add_patient(self):
        data = self.get_form_data()
        if not data["name"]:
            messagebox.showerror("Error", "Name is required")
            return
        patient = Patient(**data)
        if PatientService.add_patient(patient):
            messagebox.showinfo("Success", "Patient added successfully")
            self.clear_form()
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to add patient")

    def update_patient(self):
        if not self.selected_patient_id:
            messagebox.showwarning("Warning", "Select a patient to update")
            return
        data = self.get_form_data()
        data["id"] = self.selected_patient_id
        patient = Patient(**data)
        if PatientService.update_patient(patient):
            messagebox.showinfo("Success", "Patient updated successfully")
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to update patient")

    def delete_patient(self):
        if not self.selected_patient_id:
            messagebox.showwarning("Warning", "Select a patient to delete")
            return
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this patient?"):
            if PatientService.delete_patient(self.selected_patient_id):
                messagebox.showinfo("Success", "Patient deleted")
                self.clear_form()
                self.refresh_data()
            else:
                messagebox.showerror("Error", "Failed to delete patient")

    def on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        item = self.tree.item(selected[0])
        patient_id = item['values'][0]
        patient = PatientService.get_patient_by_id(patient_id)
        if patient:
            self.selected_patient_id = patient.id
            self.clear_form()
            for field, ent in self.entries.items():
                val = getattr(patient, field)
                if val is not None:
                    ent.insert(0, str(val))

    def clear_form(self):
        self.selected_patient_id = None
        for ent in self.entries.values():
            ent.delete(0, tk.END)
