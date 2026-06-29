import re
import sqlite3
import hashlib

def init_db():
    """Creates a local database to store hashed passwords and prevent reuse."""
    conn = sqlite3.connect('password_history.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS password_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password_hash TEXT UNIQUE
        )
    ''')
    conn.commit()
    return conn

def hash_password(password):
    """Hashes the password using SHA-256 for secure database storage."""
    return hashlib.sha256(password.encode()).hexdigest()

def is_password_reused(password, conn):
    """Checks the database to see if the password has been used before."""
    cursor = conn.cursor()
    p_hash = hash_password(password)
    cursor.execute('SELECT 1 FROM password_history WHERE password_hash = ?', (p_hash,))
    return cursor.fetchone() is not None

def save_password(password, conn):
    """Saves the new password hash to the database."""
    cursor = conn.cursor()
    p_hash = hash_password(password)
    try:
        cursor.execute('INSERT INTO password_history (password_hash) VALUES (?)', (p_hash,))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def check_strength(password):
    """Evaluates password length, complexity, and uniqueness."""
    score = 0
    feedback = []

    # 1. Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password is too short (Minimum 8 characters, 12+ preferred).")

    # 2. Complexity Checks
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z).")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers (0-9).")

    if re.search(r"[ !@#$%^&*(),.?\":{}|<>_+-]", password):
        score += 1
    else:
        feedback.append("Add special characters (e.g., @, #, $, %).")

    # 3. Uniqueness / Common Pattern Check
    # Checks for sequential sequences like '123' or 'abc'
    if re.search(r"(123|abc|password|qwerty)", password.lower()):
        score -= 2
        feedback.append("Avoid obvious common words or sequences like '123' or 'password'.")

    # Determine Rating
    if score >= 5:
        rating = "STRONG"
    elif 3 <= score < 5:
        rating = "MEDIUM"
    else:
        rating = "WEAK"

    return rating, feedback

def suggest_alternative(password):
    """Generates a stronger alternative based on the user's input."""
    alternative = password
    if not re.search(r"[A-Z]", alternative): alternative += "X"
    if not re.search(r"[a-z]", alternative): alternative += "x"
    if not re.search(r"\d", alternative): alternative += "7"
    if not re.search(r"[ !@#$%^&*()]", alternative): alternative += "!"
    while len(alternative) < 12:
        alternative += "9#"
    return alternative

# Main Application Execution
if __name__ == "__main__":
    db_conn = init_db()
    print("=== Thiranex Cyber Security: Password Analyzer ===")
    
    user_password = input("Enter a password to test: ").strip()
    
    # Check Database Reuse First
    if is_password_reused(user_password, db_conn):
        print("\n[!] ERROR: This password has been used before. Choose a new one.")
    else:
        # Check Strength
        rating, improvements = check_strength(user_password)
        print(f"\nPassword Strength: {rating}")
        
        if rating != "STRONG":
            print("\nSuggestions to improve:")
            for item in improvements:
                print(f" - {item}")
            print(f"Suggested Strong Alternative: {suggest_alternative(user_password)}")
        else:
            print("Great job! That is a secure password.")
            save_password(user_password, db_conn)
            print("Password successfully updated and saved to history.")
            
    db_conn.close()
