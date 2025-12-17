from db import get_connection

class SkillGapAnalyzer:

    _ANALYZE_QUERY = """
    SELECT e.emp_id,
           SUM(ps.required_level - NVL(es.skill_level,0)) gap
    FROM employees e
    JOIN project_skills ps ON ps.project_id=:p
    LEFT JOIN employee_skills es
         ON e.emp_id=es.emp_id AND ps.skill_name=es.skill_name
    GROUP BY e.emp_id
    ORDER BY gap
    """

    @staticmethod
    def analyze(project_id):
        con = None # Initialize con outside try block
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute(SkillGapAnalyzer._ANALYZE_QUERY, {"p": project_id})
            data = cur.fetchall()
            return data
        finally: # Ensures connection is closed even if an error occurs
            if con:
                con.close()

    @staticmethod
    def allocate_best_employees(project_id, limit=2):
        con = None
        try:
            con = get_connection()
            cur = con.cursor()
            cur.execute(SkillGapAnalyzer._ANALYZE_QUERY, {"p": project_id})
            
            best = cur.fetchmany(limit)

            for emp_id, gap in best:
                # Add allocation logic (already existing)
                cur.execute("""
                SELECT COUNT(*) FROM PROJECT_ALLOCATIONS
                WHERE PROJECT_ID=:p AND EMP_ID=:e
                """, {"p": project_id, "e": emp_id})
                
                if cur.fetchone()[0] == 0:
                    # Logic to insert into PROJECT_ALLOCATIONS table would go here
                    # For now, just confirming allocation.
                    pass 

            # Commit allocations (if insertion logic were present)
            # con.commit() 
            return best
        finally:
            if con:
                con.close()