# Community Service Tracking System

A desktop application built with **Python, Tkinter, and SQLite** to manage community-service volunteers, events, assignments, attendance, service hours, and feedback.

## Features
- Admin and volunteer login with role-based screens
- Volunteer registration and volunteer record management
- Event creation and management
- Assign volunteers to events (duplicate assignments are prevented)
- Attendance recording with service date, start time, and end time
- Automatic calculation of service hours
- Date-range service reports and total-hour summaries
- Volunteer profile, assigned events, and service history
- Feedback submission and viewing
- SQLite database with foreign-key relationships
- Password hashing using PBKDF2-HMAC-SHA256

## Technology
- Python 3.10 or newer
- Tkinter (Python standard-library GUI)
- SQLite (Python standard-library database)
- No third-party Python packages are required.

## Run the application
1. Install Python 3.10+.
2. Make sure Tkinter is included with your Python installation.
3. Download or clone this repository.
4. Open a terminal in the project folder.
5. Run: `python main.py`

The application creates `community_service.db` automatically in the current working directory when it starts.

## Demo administrator login
On the first launch, the application creates this demo administrator account:
- **Username:** `admin`
- **Password:** `admin123`
- **Login role:** Admin

This is a demonstration credential included for a student project. Do not reuse it for real organizational data or deploy the application with this default password.

## Volunteer account
Use **Volunteer Registration** on the login screen to create a volunteer account. After registration, select the Volunteer role and sign in with the username and password created during registration.

## Database tables
- `volunteers` — volunteer contact and availability details
- `users` — login credentials, roles, and optional volunteer link
- `events` — community-service event details
- `assignments` — volunteer-to-event assignments
- `attendance` — service date, start/end time, and calculated hours
- `feedback` — feedback submitted for events

## Project structure
```
Community-Service-Tracking-System/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Notes
- The executable implementation uses **SQLite** (`sqlite3`), not MySQL. Some explanatory sections in the original college report mention MySQL; the source code and this repository documentation reflect the actual SQLite implementation.
- The database file is generated locally and is intentionally excluded from Git.
- The report's test-case tables contain expected results; actual test outcomes should be filled in only after running the tests.

## License
This project is provided for educational use.