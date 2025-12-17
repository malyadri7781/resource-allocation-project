import oracledb

def get_connection():
    """
    Establishes a connection to Oracle 23ai database.
    Returns a connection object.
    """
    try:
        # Use 127.0.0.1 and default port/service
        connection = oracledb.connect(
            user="system",
            password="python",
            dsn="127.0.0.1:1521/FREEPDB1"  # Thin mode DSN format
        )
        print("✅ Successfully connected to Oracle DB")
        return connection

    except oracledb.DatabaseError as e:
        error, = e.args
        print("❌ Oracle DB connection failed")
        print("Error code:", error.code)
        print("Message:", error.message)
        raise

# Test connection (optional)
if __name__ == "__main__":
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT sysdate FROM dual")
    print("Current DB date:", cursor.fetchone()[0])
    conn.close()
