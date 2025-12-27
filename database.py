import sqlite3
import hashlib
from datetime import datetime
from typing import Optional, List, Dict, Tuple

class Database:
    """Database handler for the online voting system."""
    
    def __init__(self, db_name: str = "voting_system.db"):
        """Initialize database connection and create tables."""
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
        self.create_default_admin()
    
    def connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
    
    def create_tables(self):
        """Create all necessary tables if they don't exist."""
        # Users table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                is_admin INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Polls table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS polls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                created_by INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_active INTEGER DEFAULT 1,
                FOREIGN KEY (created_by) REFERENCES users(id)
            )
        ''')
        
        # Options table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS options (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                poll_id INTEGER NOT NULL,
                option_text TEXT NOT NULL,
                FOREIGN KEY (poll_id) REFERENCES polls(id) ON DELETE CASCADE
            )
        ''')
        
        # Votes table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS votes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                poll_id INTEGER NOT NULL,
                option_id INTEGER NOT NULL,
                voted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (poll_id) REFERENCES polls(id) ON DELETE CASCADE,
                FOREIGN KEY (option_id) REFERENCES options(id) ON DELETE CASCADE,
                UNIQUE(user_id, poll_id)
            )
        ''')
        
        self.conn.commit()
    
    def create_default_admin(self):
        """Create a default admin account if it doesn't exist."""
        try:
            password_hash = hashlib.sha256("admin123".encode()).hexdigest()
            self.cursor.execute(
                "INSERT INTO users (username, password_hash, is_admin) VALUES (?, ?, ?)",
                ("admin", password_hash, 1)
            )
            self.conn.commit()
        except sqlite3.IntegrityError:
            # Admin already exists
            pass
    
    # User Management
    def register_user(self, username: str, password: str) -> Tuple[bool, str]:
        """Register a new user."""
        try:
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            self.cursor.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
            self.conn.commit()
            return True, "Registration successful!"
        except sqlite3.IntegrityError:
            return False, "Username already exists!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def login_user(self, username: str, password: str) -> Tuple[bool, Optional[Dict], str]:
        """Authenticate user and return user data."""
        try:
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            self.cursor.execute(
                "SELECT id, username, is_admin FROM users WHERE username = ? AND password_hash = ?",
                (username, password_hash)
            )
            result = self.cursor.fetchone()
            
            if result:
                user_data = {
                    'id': result[0],
                    'username': result[1],
                    'is_admin': bool(result[2])
                }
                return True, user_data, "Login successful!"
            else:
                return False, None, "Invalid username or password!"
        except Exception as e:
            return False, None, f"Error: {str(e)}"
    
    # Poll Management
    def create_poll(self, title: str, description: str, options: List[str], created_by: int) -> Tuple[bool, str]:
        """Create a new poll with options."""
        try:
            # Insert poll
            self.cursor.execute(
                "INSERT INTO polls (title, description, created_by) VALUES (?, ?, ?)",
                (title, description, created_by)
            )
            poll_id = self.cursor.lastrowid
            
            # Insert options
            for option_text in options:
                self.cursor.execute(
                    "INSERT INTO options (poll_id, option_text) VALUES (?, ?)",
                    (poll_id, option_text)
                )
            
            self.conn.commit()
            return True, "Poll created successfully!"
        except Exception as e:
            self.conn.rollback()
            return False, f"Error: {str(e)}"
    
    def get_active_polls(self) -> List[Dict]:
        """Get all active polls."""
        self.cursor.execute('''
            SELECT p.id, p.title, p.description, p.created_at, u.username
            FROM polls p
            LEFT JOIN users u ON p.created_by = u.id
            WHERE p.is_active = 1
            ORDER BY p.created_at DESC
        ''')
        
        polls = []
        for row in self.cursor.fetchall():
            polls.append({
                'id': row[0],
                'title': row[1],
                'description': row[2],
                'created_at': row[3],
                'created_by': row[4]
            })
        return polls
    
    def get_all_polls(self) -> List[Dict]:
        """Get all polls (for admin)."""
        self.cursor.execute('''
            SELECT p.id, p.title, p.description, p.created_at, u.username, p.is_active
            FROM polls p
            LEFT JOIN users u ON p.created_by = u.id
            ORDER BY p.created_at DESC
        ''')
        
        polls = []
        for row in self.cursor.fetchall():
            polls.append({
                'id': row[0],
                'title': row[1],
                'description': row[2],
                'created_at': row[3],
                'created_by': row[4],
                'is_active': bool(row[5])
            })
        return polls
    
    def get_poll_options(self, poll_id: int) -> List[Dict]:
        """Get all options for a specific poll."""
        self.cursor.execute(
            "SELECT id, option_text FROM options WHERE poll_id = ?",
            (poll_id,)
        )
        
        options = []
        for row in self.cursor.fetchall():
            options.append({
                'id': row[0],
                'text': row[1]
            })
        return options
    
    def toggle_poll_status(self, poll_id: int) -> Tuple[bool, str]:
        """Toggle poll active status."""
        try:
            self.cursor.execute(
                "UPDATE polls SET is_active = NOT is_active WHERE id = ?",
                (poll_id,)
            )
            self.conn.commit()
            return True, "Poll status updated!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def delete_poll(self, poll_id: int) -> Tuple[bool, str]:
        """Delete a poll and all associated data."""
        try:
            self.cursor.execute("DELETE FROM polls WHERE id = ?", (poll_id,))
            self.conn.commit()
            return True, "Poll deleted successfully!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    # Voting
    def submit_vote(self, user_id: int, poll_id: int, option_id: int) -> Tuple[bool, str]:
        """Submit a vote for a poll."""
        try:
            # Check if user already voted
            self.cursor.execute(
                "SELECT id FROM votes WHERE user_id = ? AND poll_id = ?",
                (user_id, poll_id)
            )
            if self.cursor.fetchone():
                return False, "You have already voted on this poll!"
            
            # Submit vote
            self.cursor.execute(
                "INSERT INTO votes (user_id, poll_id, option_id) VALUES (?, ?, ?)",
                (user_id, poll_id, option_id)
            )
            self.conn.commit()
            return True, "Vote submitted successfully!"
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def has_user_voted(self, user_id: int, poll_id: int) -> bool:
        """Check if user has already voted on a poll."""
        self.cursor.execute(
            "SELECT id FROM votes WHERE user_id = ? AND poll_id = ?",
            (user_id, poll_id)
        )
        return self.cursor.fetchone() is not None
    
    def get_user_vote(self, user_id: int, poll_id: int) -> Optional[int]:
        """Get the option_id that the user voted for on a specific poll."""
        self.cursor.execute(
            "SELECT option_id FROM votes WHERE user_id = ? AND poll_id = ?",
            (user_id, poll_id)
        )
        result = self.cursor.fetchone()
        return result[0] if result else None
    
    def get_poll_results(self, poll_id: int) -> List[Dict]:
        """Get voting results for a poll."""
        self.cursor.execute('''
            SELECT o.id, o.option_text, COUNT(v.id) as vote_count
            FROM options o
            LEFT JOIN votes v ON o.id = v.option_id
            WHERE o.poll_id = ?
            GROUP BY o.id, o.option_text
            ORDER BY vote_count DESC
        ''', (poll_id,))
        
        results = []
        total_votes = 0
        
        # First pass: get vote counts
        for row in self.cursor.fetchall():
            vote_count = row[2]
            total_votes += vote_count
            results.append({
                'id': row[0],
                'text': row[1],
                'votes': vote_count,
                'percentage': 0.0
            })
        
        # Second pass: calculate percentages
        for result in results:
            if total_votes > 0:
                result['percentage'] = (result['votes'] / total_votes) * 100
        
        return results
    
    def get_total_votes(self, poll_id: int) -> int:
        """Get total number of votes for a poll."""
        self.cursor.execute(
            "SELECT COUNT(*) FROM votes WHERE poll_id = ?",
            (poll_id,)
        )
        return self.cursor.fetchone()[0]
    
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
