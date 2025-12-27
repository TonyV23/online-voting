import tkinter as tk
from tkinter import messagebox, ttk

class VotingFrame(tk.Frame):
    """Main voting interface for users."""
    
    def __init__(self, parent, db, user_data, on_logout):
        super().__init__(parent, bg="#f0f0f0")
        self.db = db
        self.user_data = user_data
        self.on_logout = on_logout
        self.setup_ui()
        self.load_polls()
    
    def setup_ui(self):
        """Setup the voting UI."""
        # Header
        header = tk.Frame(self, bg="#2c3e50", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        # Welcome message
        welcome_label = tk.Label(
            header,
            text=f"Welcome, {self.user_data['username']}! 👋",
            font=("Arial", 18, "bold"),
            bg="#2c3e50",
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
        
        # Refresh button
        refresh_btn = tk.Button(
            header,
            text="🔄 Refresh",
            font=("Arial", 11),
            bg="#3498db",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            command=self.load_polls
        )
        refresh_btn.pack(side=tk.RIGHT, padx=5, pady=20)
        
        # Title
        title_frame = tk.Frame(self, bg="#f0f0f0")
        title_frame.pack(fill=tk.X, pady=(20, 10))
        
        title_label = tk.Label(
            title_frame,
            text="📊 Active Polls",
            font=("Arial", 24, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        title_label.pack()
        
        # Scrollable frame for polls
        canvas_frame = tk.Frame(self, bg="#f0f0f0")
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Canvas and scrollbar
        self.canvas = tk.Canvas(canvas_frame, bg="#f0f0f0", highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#f0f0f0")
        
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
    
    def load_polls(self):
        """Load and display all active polls."""
        # Clear existing polls
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        polls = self.db.get_active_polls()
        
        if not polls:
            no_polls_label = tk.Label(
                self.scrollable_frame,
                text="No active polls available at the moment.",
                font=("Arial", 14),
                bg="#f0f0f0",
                fg="#7f8c8d"
            )
            no_polls_label.pack(pady=50)
            return
        
        for poll in polls:
            self.create_poll_card(poll)
    
    def create_poll_card(self, poll):
        """Create a card for a single poll."""
        # Card frame
        card = tk.Frame(
            self.scrollable_frame,
            bg="white",
            relief=tk.SOLID,
            borderwidth=1
        )
        card.pack(fill=tk.X, pady=10, padx=10)
        
        # Poll info
        info_frame = tk.Frame(card, bg="white")
        info_frame.pack(fill=tk.X, padx=20, pady=(15, 10))
        
        # Title
        title_label = tk.Label(
            info_frame,
            text=poll['title'],
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2c3e50",
            anchor="w"
        )
        title_label.pack(fill=tk.X)
        
        # Description
        if poll['description']:
            desc_label = tk.Label(
                info_frame,
                text=poll['description'],
                font=("Arial", 11),
                bg="white",
                fg="#7f8c8d",
                anchor="w",
                wraplength=600
            )
            desc_label.pack(fill=tk.X, pady=(5, 0))
        
        # Created by
        created_label = tk.Label(
            info_frame,
            text=f"Created by: {poll['created_by']} • {poll['created_at'][:16]}",
            font=("Arial", 9, "italic"),
            bg="white",
            fg="#95a5a6",
            anchor="w"
        )
        created_label.pack(fill=tk.X, pady=(5, 0))
        
        # Check if user has voted
        has_voted = self.db.has_user_voted(self.user_data['id'], poll['id'])
        
        if has_voted:
            # Show results
            self.show_poll_results(card, poll['id'])
        else:
            # Show voting options
            self.show_voting_options(card, poll['id'])
    
    def show_voting_options(self, parent, poll_id):
        """Display voting options for a poll."""
        options_frame = tk.Frame(parent, bg="white")
        options_frame.pack(fill=tk.X, padx=20, pady=(10, 15))
        
        options = self.db.get_poll_options(poll_id)
        selected_option = tk.IntVar()
        
        for i, option in enumerate(options):
            rb = tk.Radiobutton(
                options_frame,
                text=option['text'],
                variable=selected_option,
                value=option['id'],
                font=("Arial", 12),
                bg="white",
                fg="#2c3e50",
                selectcolor="#3498db",
                activebackground="white",
                cursor="hand2"
            )
            rb.pack(anchor="w", pady=5)
        
        # Vote button
        vote_btn = tk.Button(
            options_frame,
            text="Submit Vote",
            font=("Arial", 11, "bold"),
            bg="#27ae60",
            fg="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            command=lambda: self.submit_vote(poll_id, selected_option.get())
        )
        vote_btn.pack(pady=(10, 0))
    
    def show_poll_results(self, parent, poll_id):
        """Display results for a poll the user has voted on."""
        results_frame = tk.Frame(parent, bg="white")
        results_frame.pack(fill=tk.X, padx=20, pady=(10, 15))
        
        # Voted indicator
        voted_label = tk.Label(
            results_frame,
            text="✓ You have voted on this poll",
            font=("Arial", 10, "bold"),
            bg="#d4edda",
            fg="#155724",
            padx=10,
            pady=5
        )
        voted_label.pack(fill=tk.X, pady=(0, 10))
        
        results = self.db.get_poll_results(poll_id)
        total_votes = self.db.get_total_votes(poll_id)
        
        # Get user's vote
        user_voted_option_id = self.db.get_user_vote(self.user_data['id'], poll_id)
        
        # Total votes
        total_label = tk.Label(
            results_frame,
            text=f"Total Votes: {total_votes}",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#2c3e50"
        )
        total_label.pack(anchor="w", pady=(0, 10))
        
        # Results
        for result in results:
            is_user_choice = (result['id'] == user_voted_option_id)
            
            # Different background for user's choice
            result_bg = "#fff3cd" if is_user_choice else "white"
            result_item = tk.Frame(results_frame, bg=result_bg, relief=tk.SOLID if is_user_choice else tk.FLAT, borderwidth=1 if is_user_choice else 0)
            result_item.pack(fill=tk.X, pady=5)
            
            # Add padding if it's user's choice
            if is_user_choice:
                inner_frame = tk.Frame(result_item, bg=result_bg)
                inner_frame.pack(fill=tk.X, padx=8, pady=8)
            else:
                inner_frame = result_item
            
            # Option text and percentage with checkmark for user's vote
            vote_indicator = "✓ Your vote: " if is_user_choice else ""
            text_label = tk.Label(
                inner_frame,
                text=f"{vote_indicator}{result['text']} - {result['votes']} votes ({result['percentage']:.1f}%)",
                font=("Arial", 11, "bold" if is_user_choice else "normal"),
                bg=result_bg,
                fg="#856404" if is_user_choice else "#2c3e50",
                anchor="w"
            )
            text_label.pack(fill=tk.X)
            
            # Progress bar with different color for user's choice
            bar_frame = tk.Frame(inner_frame, bg="#ecf0f1", height=20)
            bar_frame.pack(fill=tk.X, pady=(2, 0))
            bar_frame.pack_propagate(False)
            
            if result['percentage'] > 0:
                bar_color = "#27ae60" if is_user_choice else "#3498db"
                bar = tk.Frame(bar_frame, bg=bar_color)
                bar.place(x=0, y=0, relheight=1, relwidth=result['percentage']/100)
    
    def submit_vote(self, poll_id, option_id):
        """Submit a vote."""
        if option_id == 0:
            messagebox.showerror("Error", "Please select an option!")
            return
        
        success, message = self.db.submit_vote(self.user_data['id'], poll_id, option_id)
        
        if success:
            messagebox.showinfo("Success", message)
            self.load_polls()  # Reload to show results
        else:
            messagebox.showerror("Error", message)
    
    def handle_logout(self):
        """Handle logout."""
        self.on_logout()
