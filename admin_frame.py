import tkinter as tk
from tkinter import messagebox, ttk, scrolledtext

class AdminFrame(tk.Frame):
    """Admin panel for managing polls."""
    
    def __init__(self, parent, db, user_data, on_logout):
        super().__init__(parent, bg="#f0f0f0")
        self.db = db
        self.user_data = user_data
        self.on_logout = on_logout
        self.setup_ui()
        self.load_polls()
    
    def setup_ui(self):
        """Setup the admin UI."""
        # Header
        header = tk.Frame(self, bg="#8e44ad", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        # Welcome message
        welcome_label = tk.Label(
            header,
            text=f"Admin Panel - {self.user_data['username']} 👑",
            font=("Arial", 18, "bold"),
            bg="#8e44ad",
            fg="white"
        )
        welcome_label.pack(side=tk.LEFT, padx=20, pady=20)
        
        # Logout button
        logout_btn = tk.Button(
            header,
            text="Logout",
            font=("Arial", 11),
            bg="#e74c3c",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            command=self.handle_logout
        )
        logout_btn.pack(side=tk.RIGHT, padx=20, pady=20)
        
        # Main container with two columns
        main_container = tk.Frame(self, bg="#f0f0f0")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left column - Create Poll
        left_column = tk.Frame(main_container, bg="#f0f0f0")
        left_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.create_poll_section(left_column)
        
        # Right column - Manage Polls
        right_column = tk.Frame(main_container, bg="#f0f0f0")
        right_column.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        self.create_manage_section(right_column)
    
    def create_poll_section(self, parent):
        """Create the poll creation section."""
        # Title
        title_label = tk.Label(
            parent,
            text="📝 Create New Poll",
            font=("Arial", 18, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 15))
        
        # Form frame
        form_frame = tk.Frame(parent, bg="white", relief=tk.SOLID, borderwidth=1)
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # Inner padding
        inner_frame = tk.Frame(form_frame, bg="white")
        inner_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Poll Title
        tk.Label(
            inner_frame,
            text="Poll Title:",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#2c3e50"
        ).pack(anchor="w", pady=(0, 5))
        
        self.poll_title = tk.Entry(
            inner_frame,
            font=("Arial", 11),
            relief=tk.SOLID,
            borderwidth=1
        )
        self.poll_title.pack(fill=tk.X, pady=(0, 15))
        
        # Poll Description
        tk.Label(
            inner_frame,
            text="Description (optional):",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#2c3e50"
        ).pack(anchor="w", pady=(0, 5))
        
        self.poll_description = scrolledtext.ScrolledText(
            inner_frame,
            font=("Arial", 11),
            height=3,
            relief=tk.SOLID,
            borderwidth=1,
            wrap=tk.WORD
        )
        self.poll_description.pack(fill=tk.X, pady=(0, 15))
        
        # Options
        tk.Label(
            inner_frame,
            text="Options (one per line, minimum 2):",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#2c3e50"
        ).pack(anchor="w", pady=(0, 5))
        
        self.poll_options = scrolledtext.ScrolledText(
            inner_frame,
            font=("Arial", 11),
            height=6,
            relief=tk.SOLID,
            borderwidth=1,
            wrap=tk.WORD
        )
        self.poll_options.pack(fill=tk.X, pady=(0, 20))
        
        # Create button
        create_btn = tk.Button(
            inner_frame,
            text="Create Poll",
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            pady=10,
            command=self.create_poll
        )
        create_btn.pack(fill=tk.X)
    
    def create_manage_section(self, parent):
        """Create the poll management section."""
        # Title
        title_label = tk.Label(
            parent,
            text="⚙️ Manage Polls",
            font=("Arial", 18, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        title_label.pack(pady=(0, 15))
        
        # Refresh button
        refresh_btn = tk.Button(
            parent,
            text="🔄 Refresh",
            font=("Arial", 10),
            bg="#3498db",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=15,
            pady=5,
            command=self.load_polls
        )
        refresh_btn.pack(anchor="e", pady=(0, 10))
        
        # Scrollable frame
        canvas_frame = tk.Frame(parent, bg="white", relief=tk.SOLID, borderwidth=1)
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        # Canvas and scrollbar
        self.canvas = tk.Canvas(canvas_frame, bg="white", highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="white")
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind mousewheel
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
    
    def _on_mousewheel(self, event):
        """Handle mousewheel scrolling."""
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def create_poll(self):
        """Create a new poll."""
        title = self.poll_title.get().strip()
        description = self.poll_description.get("1.0", tk.END).strip()
        options_text = self.poll_options.get("1.0", tk.END).strip()
        
        if not title:
            messagebox.showerror("Error", "Please enter a poll title!")
            return
        
        if not options_text:
            messagebox.showerror("Error", "Please enter poll options!")
            return
        
        # Parse options
        options = [opt.strip() for opt in options_text.split('\n') if opt.strip()]
        
        if len(options) < 2:
            messagebox.showerror("Error", "Please enter at least 2 options!")
            return
        
        # Create poll
        success, message = self.db.create_poll(title, description, options, self.user_data['id'])
        
        if success:
            messagebox.showinfo("Success", message)
            # Clear form
            self.poll_title.delete(0, tk.END)
            self.poll_description.delete("1.0", tk.END)
            self.poll_options.delete("1.0", tk.END)
            # Reload polls
            self.load_polls()
        else:
            messagebox.showerror("Error", message)
    
    def load_polls(self):
        """Load and display all polls."""
        # Clear existing polls
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        polls = self.db.get_all_polls()
        
        if not polls:
            no_polls_label = tk.Label(
                self.scrollable_frame,
                text="No polls created yet.",
                font=("Arial", 12),
                bg="white",
                fg="#7f8c8d"
            )
            no_polls_label.pack(pady=30)
            return
        
        for poll in polls:
            self.create_poll_item(poll)
    
    def create_poll_item(self, poll):
        """Create a list item for a poll."""
        # Item frame
        item_frame = tk.Frame(
            self.scrollable_frame,
            bg="#ecf0f1",
            relief=tk.SOLID,
            borderwidth=1
        )
        item_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Content frame
        content_frame = tk.Frame(item_frame, bg="#ecf0f1")
        content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Title
        title_label = tk.Label(
            content_frame,
            text=poll['title'],
            font=("Arial", 12, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50",
            anchor="w"
        )
        title_label.pack(fill=tk.X)
        
        # Status and votes
        total_votes = self.db.get_total_votes(poll['id'])
        status_text = "🟢 Active" if poll['is_active'] else "🔴 Inactive"
        
        info_label = tk.Label(
            content_frame,
            text=f"{status_text} • {total_votes} votes • Created: {poll['created_at'][:16]}",
            font=("Arial", 9),
            bg="#ecf0f1",
            fg="#7f8c8d",
            anchor="w"
        )
        info_label.pack(fill=tk.X)
        
        # Buttons frame
        buttons_frame = tk.Frame(item_frame, bg="#ecf0f1")
        buttons_frame.pack(side=tk.RIGHT, padx=10, pady=10)
        
        # Toggle status button
        toggle_text = "Deactivate" if poll['is_active'] else "Activate"
        toggle_color = "#e67e22" if poll['is_active'] else "#27ae60"
        
        toggle_btn = tk.Button(
            buttons_frame,
            text=toggle_text,
            font=("Arial", 9),
            bg=toggle_color,
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=10,
            pady=5,
            command=lambda p=poll['id']: self.toggle_poll(p)
        )
        toggle_btn.pack(side=tk.LEFT, padx=2)
        
        # View results button
        results_btn = tk.Button(
            buttons_frame,
            text="Results",
            font=("Arial", 9),
            bg="#3498db",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=10,
            pady=5,
            command=lambda p=poll: self.view_results(p)
        )
        results_btn.pack(side=tk.LEFT, padx=2)
        
        # Delete button
        delete_btn = tk.Button(
            buttons_frame,
            text="Delete",
            font=("Arial", 9),
            bg="#e74c3c",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=10,
            pady=5,
            command=lambda p=poll['id']: self.delete_poll(p)
        )
        delete_btn.pack(side=tk.LEFT, padx=2)
    
    def toggle_poll(self, poll_id):
        """Toggle poll active status."""
        success, message = self.db.toggle_poll_status(poll_id)
        if success:
            self.load_polls()
        else:
            messagebox.showerror("Error", message)
    
    def delete_poll(self, poll_id):
        """Delete a poll."""
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this poll? This action cannot be undone."):
            success, message = self.db.delete_poll(poll_id)
            if success:
                messagebox.showinfo("Success", message)
                self.load_polls()
            else:
                messagebox.showerror("Error", message)
    
    def view_results(self, poll):
        """View detailed results for a poll."""
        # Create results window
        results_window = tk.Toplevel(self)
        results_window.title(f"Results: {poll['title']}")
        results_window.geometry("600x500")
        results_window.configure(bg="white")
        
        # Title
        title_label = tk.Label(
            results_window,
            text=poll['title'],
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        title_label.pack(pady=20)
        
        # Total votes
        total_votes = self.db.get_total_votes(poll['id'])
        total_label = tk.Label(
            results_window,
            text=f"Total Votes: {total_votes}",
            font=("Arial", 14),
            bg="white",
            fg="#7f8c8d"
        )
        total_label.pack(pady=(0, 20))
        
        # Results frame
        results_frame = tk.Frame(results_window, bg="white")
        results_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=(0, 20))
        
        results = self.db.get_poll_results(poll['id'])
        
        for result in results:
            # Result item
            item_frame = tk.Frame(results_frame, bg="white")
            item_frame.pack(fill=tk.X, pady=10)
            
            # Option text and stats
            text_label = tk.Label(
                item_frame,
                text=f"{result['text']}",
                font=("Arial", 12, "bold"),
                bg="white",
                fg="#2c3e50",
                anchor="w"
            )
            text_label.pack(fill=tk.X)
            
            stats_label = tk.Label(
                item_frame,
                text=f"{result['votes']} votes ({result['percentage']:.1f}%)",
                font=("Arial", 10),
                bg="white",
                fg="#7f8c8d",
                anchor="w"
            )
            stats_label.pack(fill=tk.X, pady=(2, 5))
            
            # Progress bar
            bar_frame = tk.Frame(item_frame, bg="#ecf0f1", height=25)
            bar_frame.pack(fill=tk.X)
            bar_frame.pack_propagate(False)
            
            if result['percentage'] > 0:
                bar = tk.Frame(bar_frame, bg="#8e44ad")
                bar.place(x=0, y=0, relheight=1, relwidth=result['percentage']/100)
        
        # Close button
        close_btn = tk.Button(
            results_window,
            text="Close",
            font=("Arial", 11),
            bg="#95a5a6",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=30,
            pady=8,
            command=results_window.destroy
        )
        close_btn.pack(pady=(0, 20))
    
    def handle_logout(self):
        """Handle logout."""
        self.on_logout()
