from db import get_connection

class Project:

    @staticmethod
    def add_project(pid, name, priority):
        con = None
        try:
            con = get_connection()
            cur = con.cursor()

            # --- Integrity Check 1: Prevent duplicate Project ID ---
            cur.execute("SELECT COUNT(*) FROM PROJECTS WHERE PROJECT_ID=:p", {"p": pid})
            if cur.fetchone()[0] > 0:
                raise Exception(f"Project ID {pid} already exists.")
            # ----------------------------------------------------
            
            cur.execute("INSERT INTO PROJECTS VALUES (:1,:2,:3)", (pid, name, priority))
            con.commit()
        finally:
            if con:
                con.close()

    @staticmethod
    def add_required_skill(rid, pid, skill, level):
        con = None
        try:
            con = get_connection()
            cur = con.cursor()
            
            # --- Integrity Check 2: Prevent duplicate Requirement ID (or unique constraint violation) ---
            cur.execute("SELECT COUNT(*) FROM PROJECT_SKILLS WHERE REQ_ID=:r", {"r": rid})
            if cur.fetchone()[0] > 0:
                raise Exception(f"Requirement ID {rid} already exists.")
            # ------------------------------------------------------------------------------------------

            cur.execute(
                "INSERT INTO PROJECT_SKILLS VALUES (:1,:2,:3,:4)",
                (rid, pid, skill, level)
            )
            con.commit()
        finally:
            if con:
                con.close()