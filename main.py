import tkinter as tk
from tkinter import messagebox
from database import Database
from auth_frame import AuthFrame
from voting_frame import VotingFrame
from admin_frame import AdminFrame

class VotingSystemApp:
    """Main application class for the Online Voting System."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Online Voting System")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f0f0")
        
        # Center window on screen
        self.center_window()
        
        # Initialize database
        self.db = Database()
        
        # Current user data
        self.current_user = None
        
        # Current frame
        self.current_frame = None
        
        # Show authentication frame
        self.show_auth_frame()
    
    def center_window(self):
        """Center the window on the screen."""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def clear_frame(self):
        """Clear the current frame."""
        if self.current_frame:
            self.current_frame.destroy()
            self.current_frame = None
    
    def show_auth_frame(self):
        """Show the authentication frame."""
        self.clear_frame()
        self.current_frame = AuthFrame(self.root, self.db, self.on_login_success)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
    
    def show_voting_frame(self):
        """Show the voting frame."""
        self.clear_frame()
        self.current_frame = VotingFrame(self.root, self.db, self.current_user, self.on_logout)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
    
    def show_admin_frame(self):
        """Show the admin frame."""
        self.clear_frame()
        self.current_frame = AdminFrame(self.root, self.db, self.current_user, self.on_logout)
        self.current_frame.pack(fill=tk.BOTH, expand=True)
    
    def on_login_success(self, user_data):
        """Handle successful login."""
        self.current_user = user_data
        
        if user_data['is_admin']:
            self.show_admin_frame()
        else:
            self.show_voting_frame()
    
    def on_logout(self):
        """Handle logout."""
        self.current_user = None
        self.show_auth_frame()
    
    def run(self):
        """Run the application."""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        """Handle window closing."""
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.db.close()
            self.root.destroy()

if __name__ == "__main__":
    app = VotingSystemApp()
    app.run()
