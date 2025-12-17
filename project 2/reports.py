from db import get_connection

def employee_skill_report():
    con = None
    try:
        con = get_connection()
        cur = con.cursor()

        cur.execute("""
        SELECT e.name, s.skill_name, s.skill_level
        FROM employees e
        JOIN employee_skills s ON e.emp_id=s.emp_id
        """)

        # Fetch all results inside the try block
        data = cur.fetchall() 
        
        # You can process or print the data after fetching
        for row in data:
            print(row)
            
        return data # Return data for potential use in GUI/Web app
    finally:
        if con:
            con.close()