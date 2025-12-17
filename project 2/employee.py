from db import get_connection

class Employee:

    @staticmethod
    def add_employee(emp_id, name, role, exp):
        con = None
        try:
            con = get_connection()
            cur = con.cursor()

            # Check for existing employee (Good integrity check)
            cur.execute("SELECT COUNT(*) FROM EMPLOYEES WHERE EMP_ID=:e", {"e": emp_id})
            if cur.fetchone()[0] > 0:
                raise Exception(f"Employee ID {emp_id} already exists.")

            cur.execute(
                "INSERT INTO EMPLOYEES VALUES (:1,:2,:3,:4)",
                (emp_id, name, role, exp)
            )
            con.commit()
        finally:
            if con:
                con.close()


    @staticmethod
    def add_multiple_skills(emp_id, skills):
        con = None
        try:
            con = get_connection()
            cur = con.cursor()

            for skill, level in skills:
                # 1. Try to UPDATE existing skill
                cur.execute("""
                UPDATE EMPLOYEE_SKILLS
                SET SKILL_LEVEL = :l
                WHERE EMP_ID = :e AND SKILL_NAME = :s
                """, {"l": level, "e": emp_id, "s": skill})
                
                # Check if the UPDATE affected any row
                if cur.rowcount == 0:
                    # 2. If no row was updated (skill didn't exist), INSERT
                    cur.execute("""
                    INSERT INTO EMPLOYEE_SKILLS
                    VALUES (EMPLOYEE_SKILL_SEQ.NEXTVAL, 
                            :e,:s,:l)
                    """, {"e": emp_id, "s": skill, "l": level})

            con.commit()
        finally:
            if con:
                con.close()