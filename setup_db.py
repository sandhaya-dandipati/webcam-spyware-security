import sqlite3
import os
import sys # NEW: Add this line

def initialize_database():
    # Determine the base directory of the application
    # This checks if the script is running inside a PyInstaller bundle
    if getattr(sys, 'frozen', False):
        # If it's an EXE, the path is where the EXE is located
        application_path = os.path.dirname(sys.executable)
    else:
        # If it's just a Python script, use the script's directory
        application_path = os.path.dirname(os.path.abspath(__file__))

    # Construct the full path to the database.db file
    # It will be created/accessed next to your .exe
    db_path = os.path.join(application_path, "database.db")

    # Connect to database using the dynamic path
    conn = sqlite3.connect(db_path) # MODIFIED LINE
    cursor = conn.cursor()

    # Create 'users' table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            face_data BLOB
        )
    ''')

    conn.commit()
    conn.close()

if __name__ == "__main__":
    initialize_database()
    print("✅ Database initialized successfully!")