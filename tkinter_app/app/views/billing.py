import tkinter as tk
from tkinter import ttk, messagebox
from app.utils.style import *
from app.models.billing import Billing
from app.services.billing_service import BillingService
from app.services.patient_service import PatientService

class BillingView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=CONTENT_BG)
        self.controller = controller

        header = tk.Frame(self, bg=WHITE, padx=20, pady=10)
        header.pack(fill="x")
        tk.Button(header, text="← Back to Dashboard", font=FONT_NORMAL, bg=PRIMARY_COLOR, fg=WHITE, 
                  command=lambda: controller.show_frame("DashboardView")).pack(side="left")
        tk.Label(header, text="Billing & Payments", font=FONT_TITLE, bg=WHITE, fg=PRIMARY_COLOR).pack(side="left", padx=20)

        content = tk.Frame(self, bg=CONTENT_BG, padx=20, pady=20)
        content.pack(fill="both", expand=True)

        form_frame = tk.LabelFrame(content, text="Generate Bill", bg=CONTENT_BG, font=FONT_HEADING, padx=10, pady=10)
        form_frame.pack(side="left", fill="y", padx=(0, 20))

        tk.Label(form_frame, text="Patient", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=0, column=0, sticky="w", pady=5)
        self.cb_patient = ttk.Combobox(form_frame, font=FONT_NORMAL, width=27)
        self.cb_patient.grid(row=0, column=1, pady=5)

        tk.Label(form_frame, text="Date (YYYY-MM-DD)", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=1, column=0, sticky="w", pady=5)
        self.ent_date = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
        self.ent_date.grid(row=1, column=1, pady=5)

        tk.Label(form_frame, text="Consultation Fee", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=2, column=0, sticky="w", pady=5)
        self.ent_consult = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
        self.ent_consult.insert(0, "0.00")
        self.ent_consult.grid(row=2, column=1, pady=5)

        tk.Label(form_frame, text="Medicine Charges", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=3, column=0, sticky="w", pady=5)
        self.ent_medicine = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
        self.ent_medicine.insert(0, "0.00")
        self.ent_medicine.grid(row=3, column=1, pady=5)

        tk.Label(form_frame, text="Test Charges", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=4, column=0, sticky="w", pady=5)
        self.ent_tests = ttk.Entry(form_frame, font=FONT_NORMAL, width=30)
        self.ent_tests.insert(0, "0.00")
        self.ent_tests.grid(row=4, column=1, pady=5)

        tk.Label(form_frame, text="Status", bg=CONTENT_BG, font=FONT_NORMAL).grid(row=5, column=0, sticky="w", pady=5)
        self.cb_status = ttk.Combobox(form_frame, values=["Unpaid", "Paid"], font=FONT_NORMAL, width=27)
        self.cb_status.set("Unpaid")
        self.cb_status.grid(row=5, column=1, pady=5)

        btn_frame = tk.Frame(form_frame, bg=CONTENT_BG)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)
        tk.Button(btn_frame, text="Generate Bill", bg=SUCCESS_COLOR, fg=WHITE, command=self.generate_bill).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Mark Paid", bg=PRIMARY_COLOR, fg=WHITE, command=self.mark_paid).pack(side="left", padx=5)

        list_frame = tk.Frame(content, bg=CONTENT_BG)
        list_frame.pack(side="right", fill="both", expand=True)

        columns = ("ID", "Patient ID", "Total Amount", "Status", "Date")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.patient_dict = {}
        self.selected_bill_id = None

    def refresh_data(self):
        patients = PatientService.get_all_patients()
        self.patient_dict = {f"{p.name} (ID:{p.id})": p.id for p in patients}
        self.cb_patient['values'] = list(self.patient_dict.keys())

        for item in self.tree.get_children():
            self.tree.delete(item)
        bills = BillingService.get_all_bills()
        for b in bills:
            self.tree.insert("", tk.END, values=(b.id, b.patient_id, b.total_amount, b.status, b.bill_date))

    def generate_bill(self):
        p_val = self.cb_patient.get()
        if not p_val or not self.ent_date.get():
            messagebox.showerror("Error", "Patient and Date required")
            return
        patient_id = self.patient_dict.get(p_val)
        
        try:
            consult = float(self.ent_consult.get() or 0)
            med = float(self.ent_medicine.get() or 0)
            test = float(self.ent_tests.get() or 0)
        except ValueError:
            messagebox.showerror("Error", "Amounts must be numbers")
            return

        bill = Billing(patient_id=patient_id, consultation_fee=consult, 
                       medicine_charges=med, test_charges=test, 
                       status=self.cb_status.get(), bill_date=self.ent_date.get())
        
        if BillingService.generate_bill(bill):
            messagebox.showinfo("Success", "Bill generated")
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to generate bill")

    def mark_paid(self):
        if not self.selected_bill_id:
            messagebox.showwarning("Warning", "Select a bill")
            return
        if BillingService.update_bill_status(self.selected_bill_id, 'Paid'):
            messagebox.showinfo("Success", "Marked as Paid")
            self.refresh_data()
        else:
            messagebox.showerror("Error", "Failed to update status")

    def on_select(self, event):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            self.selected_bill_id = item['values'][0]
