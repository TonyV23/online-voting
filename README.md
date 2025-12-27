# Online Voting System

A comprehensive Tkinter-based voting application with user authentication, poll management, and real-time results visualization.

## Features

- 🔐 **User Authentication**: Secure registration and login system with password hashing
- 🗳️ **Voting Interface**: Clean UI for viewing and voting on active polls
- 👑 **Admin Panel**: Create and manage polls, view detailed statistics
- 📊 **Results Visualization**: Real-time vote counting with progress bars
- 💾 **Data Persistence**: SQLite database for reliable data storage

## Installation

1. Ensure you have Python 3.x installed
2. No additional packages required - uses only Python standard library (tkinter, sqlite3, hashlib)

## Running the Application

```bash
python main.py
```

## Default Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

## Usage Guide

### For Regular Users

1. **Register**: Create a new account on the Register tab
   - Username must be at least 3 characters
   - Password must be at least 6 characters

2. **Login**: Enter your credentials on the Login tab

3. **Vote**: 
   - Browse active polls
   - Select your choice
   - Click "Submit Vote"
   - View results after voting

4. **View Results**: After voting, you can see real-time results with vote counts and percentages

### For Administrators

1. **Login**: Use admin credentials or create an admin account

2. **Create Polls**:
   - Enter poll title
   - Add description (optional)
   - Enter options (one per line, minimum 2)
   - Click "Create Poll"

3. **Manage Polls**:
   - Activate/Deactivate polls
   - View detailed results
   - Delete polls

4. **View Statistics**: Click "Results" on any poll to see detailed voting statistics

## File Structure

```
online_voting_system/
├── main.py              # Application entry point
├── database.py          # Database handler and operations
├── auth_frame.py        # Authentication UI (login/register)
├── voting_frame.py      # Voting interface for users
├── admin_frame.py       # Admin panel for poll management
├── voting_system.db     # SQLite database (created on first run)
└── README.md           # This file
```

## Database Schema

### Tables

- **users**: User accounts (id, username, password_hash, is_admin, created_at)
- **polls**: Poll information (id, title, description, created_by, created_at, is_active)
- **options**: Poll options (id, poll_id, option_text)
- **votes**: Vote records (id, user_id, poll_id, option_id, voted_at)

## Security Features

- Password hashing using SHA-256
- Unique constraint on user votes (one vote per poll per user)
- Input validation for all forms
- SQL injection protection through parameterized queries

## Technical Details

- **GUI Framework**: Tkinter
- **Database**: SQLite3
- **Password Hashing**: hashlib (SHA-256)
- **Python Version**: 3.x

## Troubleshooting

**Issue**: Application won't start
- **Solution**: Ensure Python 3.x is installed and tkinter is available

**Issue**: Can't create polls
- **Solution**: Make sure you're logged in as an admin

**Issue**: Database errors
- **Solution**: Delete `voting_system.db` and restart the application to recreate the database

## Future Enhancements

- Email verification
- Password recovery
- Poll expiration dates
- Multiple choice voting
- Export results to CSV/PDF
- User profile management
- Vote history tracking

## License

This project is created for educational purposes.
