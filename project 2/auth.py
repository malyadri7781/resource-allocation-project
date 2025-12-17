import hashlib
from db import get_connection

def hash_password(password):
    """
    Hashes the password using SHA-256 (for demonstration).
    NOTE: For production, use a dedicated library like bcrypt or Argon2 for better security.
    """
    return hashlib.sha256(password.encode()).hexdigest()

def login(username, password):
    con = None
    try:
        con = get_connection()
        cur = con.cursor()
        
        # Calculate the secure hash of the password provided by the user
        hashed_password = hash_password(password)

        cur.execute(
            # Using your corrected column name
            "SELECT ROLE FROM USERS WHERE USERNAME=:u AND USER_PASSWORD=:p",
            {"u": username, "p": hashed_password} 
        )

        row = cur.fetchone()
        
        if not row:
            raise Exception("Invalid credentials") 
        return row[0]
    finally:
        if con:
            con.close()