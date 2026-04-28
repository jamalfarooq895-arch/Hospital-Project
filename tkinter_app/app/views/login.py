import tkinter as tk
from tkinter import ttk, messagebox
from app.utils.style import *
from app.services.auth import AuthService

class LoginView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=SIDEBAR_BG)
        self.controller = controller

        # Center frame
        login_frame = tk.Frame(self, bg=WHITE, padx=40, pady=40)
        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        lbl_title = tk.Label(login_frame, text="Hospital Login", font=FONT_TITLE, bg=WHITE, fg=PRIMARY_COLOR)
        lbl_title.pack(pady=(0, 20))

        tk.Label(login_frame, text="Username", font=FONT_NORMAL, bg=WHITE).pack(anchor="w")
        self.ent_username = ttk.Entry(login_frame, font=FONT_NORMAL, width=30)
        self.ent_username.pack(pady=(0, 10))

        tk.Label(login_frame, text="Password", font=FONT_NORMAL, bg=WHITE).pack(anchor="w")
        self.ent_password = ttk.Entry(login_frame, font=FONT_NORMAL, width=30, show="*")
        self.ent_password.pack(pady=(0, 20))

        btn_login = tk.Button(login_frame, text="Login", font=FONT_HEADING, bg=PRIMARY_COLOR, fg=WHITE, 
                              command=self.login, width=25, relief="flat")
        btn_login.pack(pady=10)

    def login(self):
        username = self.ent_username.get()
        password = self.ent_password.get()

        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return

        user = AuthService.authenticate(username, password)
        if user:
            self.controller.current_user = user
            self.ent_username.delete(0, tk.END)
            self.ent_password.delete(0, tk.END)
            self.controller.show_frame("DashboardView")
        else:
            messagebox.showerror("Error", "Invalid credentials")
