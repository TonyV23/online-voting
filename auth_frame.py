import tkinter as tk
from tkinter import ttk, messagebox

class AuthFrame(tk.Frame):
    """Authentication frame for login and registration."""
    
    def __init__(self, parent, db, on_login_success):
        super().__init__(parent, bg="#f0f0f0")
        self.db = db
        self.on_login_success = on_login_success
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the authentication UI."""
        # Main container
        container = tk.Frame(self, bg="#f0f0f0")
        container.place(relx=0.5, rely=0.5, anchor="center")
        
        # Title
        title_label = tk.Label(
            container,
            text="🗳️ Online Voting System",
            font=("Arial", 28, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 30))
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(container)
        self.notebook.pack(pady=10)
        
        # Login tab
        login_frame = tk.Frame(self.notebook, bg="white", padx=40, pady=30)
        self.notebook.add(login_frame, text="Login")
        self.create_login_form(login_frame)
        
        # Register tab
        register_frame = tk.Frame(self.notebook, bg="white", padx=40, pady=30)
        self.notebook.add(register_frame, text="Register")
        self.create_register_form(register_frame)
    
    def create_login_form(self, parent):
        """Create login form."""
        # Username
        tk.Label(
            parent,
            text="Username:",
            font=("Arial", 12),
            bg="white",
            fg="#2c3e50"
        ).grid(row=0, column=0, sticky="w", pady=(0, 5))
        
        self.login_username = tk.Entry(
            parent,
            font=("Arial", 12),
            width=30,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.login_username.grid(row=1, column=0, pady=(0, 15))
        
        # Password
        tk.Label(
            parent,
            text="Password:",
            font=("Arial", 12),
            bg="white",
            fg="#2c3e50"
        ).grid(row=2, column=0, sticky="w", pady=(0, 5))
        
        self.login_password = tk.Entry(
            parent,
            font=("Arial", 12),
            width=30,
            show="*",
            relief=tk.SOLID,
            borderwidth=1
        )
        self.login_password.grid(row=3, column=0, pady=(0, 20))
        self.login_password.bind("<Return>", lambda e: self.handle_login())
        
        # Login button
        login_btn = tk.Button(
            parent,
            text="Login",
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            width=28,
            height=2,
            cursor="hand2",
            relief=tk.FLAT,
            command=self.handle_login
        )
        login_btn.grid(row=4, column=0, pady=(0, 10))
        
        # Info label
        info_label = tk.Label(
            parent,
            text="Default admin: username='admin', password='admin123'",
            font=("Arial", 9, "italic"),
            bg="white",
            fg="#7f8c8d"
        )
        info_label.grid(row=5, column=0, pady=(10, 0))
    
    def create_register_form(self, parent):
        """Create registration form."""
        # Username
        tk.Label(
            parent,
            text="Username:",
            font=("Arial", 12),
            bg="white",
            fg="#2c3e50"
        ).grid(row=0, column=0, sticky="w", pady=(0, 5))
        
        self.register_username = tk.Entry(
            parent,
            font=("Arial", 12),
            width=30,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.register_username.grid(row=1, column=0, pady=(0, 15))
        
        # Password
        tk.Label(
            parent,
            text="Password:",
            font=("Arial", 12),
            bg="white",
            fg="#2c3e50"
        ).grid(row=2, column=0, sticky="w", pady=(0, 5))
        
        self.register_password = tk.Entry(
            parent,
            font=("Arial", 12),
            width=30,
            show="*",
            relief=tk.SOLID,
            borderwidth=1
        )
        self.register_password.grid(row=3, column=0, pady=(0, 15))
        
        # Confirm Password
        tk.Label(
            parent,
            text="Confirm Password:",
            font=("Arial", 12),
            bg="white",
            fg="#2c3e50"
        ).grid(row=4, column=0, sticky="w", pady=(0, 5))
        
        self.register_confirm = tk.Entry(
            parent,
            font=("Arial", 12),
            width=30,
            show="*",
            relief=tk.SOLID,
            borderwidth=1
        )
        self.register_confirm.grid(row=5, column=0, pady=(0, 20))
        self.register_confirm.bind("<Return>", lambda e: self.handle_register())
        
        # Register button
        register_btn = tk.Button(
            parent,
            text="Register",
            font=("Arial", 12, "bold"),
            bg="#2ecc71",
            fg="white",
            width=28,
            height=2,
            cursor="hand2",
            relief=tk.FLAT,
            command=self.handle_register
        )
        register_btn.grid(row=6, column=0)
    
    def handle_login(self):
        """Handle login button click."""
        username = self.login_username.get().strip()
        password = self.login_password.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please fill in all fields!")
            return
        
        success, user_data, message = self.db.login_user(username, password)
        
        if success:
            messagebox.showinfo("Success", message)
            self.on_login_success(user_data)
        else:
            messagebox.showerror("Error", message)
    
    def handle_register(self):
        """Handle registration button click."""
        username = self.register_username.get().strip()
        password = self.register_password.get()
        confirm = self.register_confirm.get()
        
        if not username or not password or not confirm:
            messagebox.showerror("Error", "Please fill in all fields!")
            return
        
        if len(username) < 3:
            messagebox.showerror("Error", "Username must be at least 3 characters!")
            return
        
        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters!")
            return
        
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        
        success, message = self.db.register_user(username, password)
        
        if success:
            messagebox.showinfo("Success", message)
            # Clear fields
            self.register_username.delete(0, tk.END)
            self.register_password.delete(0, tk.END)
            self.register_confirm.delete(0, tk.END)
            # Switch to login tab
            self.notebook.select(0)
        else:
            messagebox.showerror("Error", message)
