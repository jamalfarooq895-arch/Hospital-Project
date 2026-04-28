import tkinter as tk
from tkinter import ttk, messagebox
from app.utils.style import *
from app.models.doctor import Doctor
from app.services.doctor_service import DoctorService

class DoctorView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=CONTENT_BG)
        self.controller = controller

        # Header
        header = tk.Frame(self, bg=WHITE, padx=20, pady=10)
        header.pack(fill="x")
        
        tk.Button(header, text="← Back to Dashboard", font=FONT_NORMAL, bg=PRIMARY_COLOR, fg=WHITE, 
                  command=lambda: controller.show_frame("DashboardView")).pack(side="left")
        tk.Label(header, text="Doctor Management", font=FONT_TITLE, bg=WHITE, fg=PRIMARY_COLOR).pack(side="left", padx=20)

        # Main Content area
        content = tk.Frame(self, bg=CONTENT_BG, padx=20, pady=20)
        content.pack(fill="both", expand=True)

        # Form Frame
        form_frame = tk.LabelFrame(content, text="Doctor Details", bg=CONTENT_BG, font=FONT_HEADING, padx=10, pady=10)
        form_frame.pack(side="left", fill="y", padx=(0, 20))

        self.entries = {}
        fields = [("Name", "name"), ("Specialization", "specialization"), 
                  ("Phone", "phone"), ("Email", "email"), ("Available Days", "available_days"), 
                  ("Timings", "timings")]
        
        for i, (label, field) in enumerate(fields):
            tk.Label(form_frame, text=label, bg=CONTENT_BG, font=FONT_NORMAL).grid(row=i, column=0, sticky="w", pady=5)
            ent = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
            ent.grid(row=i, column=1, pady=5)
            self.entries[field] = ent

        self.selected_doctor_id = None

        btn_frame = tk.Frame(form_frame, bg=CONTENT_BG)
        btn_frame.grid(row=len(fields), column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="Add", bg=SUCCESS_COLOR, fg=WHITE, command=self.add_doctor).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Update", bg=PRIMARY_COLOR, fg=WHITE, command=self.update_doctor).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Delete", bg=DANGER_COLOR, fg=WHITE, command=self.delete_doctor).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side="left", padx=5)

        # List Frame
        list_frame = tk.Frame(content, bg=CONTENT_BG)
        list_frame.pack(side="right", fill="both", expand=True)

        columns = ("ID", "Name", "Specialization", "Phone", "Timings")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def refresh_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        doctors = DoctorService.get_all_doctors()
        for d in doctors:
            self.tree.insert("", tk.END, values=(d.id, d.name, d.specialization, d.phone, d.timings))

    def get_form_data(self):
        return {
            "name": self.entries["name"].get(),
            "specialization": self.entries["specialization"].get(),
            "phone": self.entries["phone"].get(),
            "email": self.entries["email"].get(),
            "available_days": self.entries["available_days"].get(),
            "timings": self.entries["timings"].get()
        }

    def add_doctor(self):
        data = self.get_form_data()
        if not data["name"]:
            messagebox.showerror("Error", "Name is required")
            return
        doctor = Doctor(**data)
        if DoctorService.add_doctor(doctor):
            messagebox.showinfo("Success", "Doctor added successfully")
            self.clear_form()
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to add doctor")

    def update_doctor(self):
        if not self.selected_doctor_id:
            messagebox.showwarning("Warning", "Select a doctor to update")
            return
        data = self.get_form_data()
        data["id"] = self.selected_doctor_id
        doctor = Doctor(**data)
        if DoctorService.update_doctor(doctor):
            messagebox.showinfo("Success", "Doctor updated successfully")
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to update doctor")

    def delete_doctor(self):
        if not self.selected_doctor_id:
            messagebox.showwarning("Warning", "Select a doctor to delete")
            return
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this doctor?"):
            if DoctorService.delete_doctor(self.selected_doctor_id):
                messagebox.showinfo("Success", "Doctor deleted")
                self.clear_form()
                self.refresh_data()
            else:
                messagebox.showerror("Error", "Failed to delete doctor")

    def on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        item = self.tree.item(selected[0])
        doctor_id = item['values'][0]
        doctor = DoctorService.get_doctor_by_id(doctor_id)
        if doctor:
            self.selected_doctor_id = doctor.id
            self.clear_form()
            for field, ent in self.entries.items():
                val = getattr(doctor, field)
                if val is not None:
                    ent.insert(0, str(val))

    def clear_form(self):
        self.selected_doctor_id = None
        for ent in self.entries.values():
            ent.delete(0, tk.END)
