from auth import login
from employee import Employee
from project import Project
from analyzer import SkillGapAnalyzer
from reports import employee_skill_report

def hr_menu():
    while True:
        print("\n--- HR MENU ---")
        print("1. Add Employee")
        print("2. Add Employee Skills")
        print("3. View Employee Skill Report")
        print("4. Logout")

        ch = input("Choice: ")

        try:
            if ch == "1":
                Employee.add_employee(
                    int(input("Emp ID: ")),
                    input("Name: "),
                    input("Role: "),
                    int(input("Experience: "))
                )
                print("✅ Employee added")

            elif ch == "2":
                emp_id = int(input("Emp ID: "))
                skills_input = input("Skills (skill:level,skill:level): ")
                
                # Input Parsing wrapped for robustness
                skill_list = []
                for s in skills_input.split(","):
                    if ":" not in s:
                        raise ValueError(f"Skill '{s}' is not in the required 'skill:level' format.")
                    name, level = s.split(":")
                    skill_list.append((name.strip(), int(level.strip())))

                Employee.add_multiple_skills(emp_id, skill_list)
                print("✅ Skills added")

            elif ch == "3":
                employee_skill_report()

            elif ch == "4":
                break

        except Exception as e:
            print("❌ Error:", e) # Clearer error output

def manager_menu():
    while True:
        print("\n--- MANAGER MENU ---")
        print("1. Add Project")
        print("2. Add Project Skills")
        print("3. Analyze Skill Gap")
        print("4. Allocate Employees")
        print("5. Logout")

        ch = input("Choice: ")

        try:
            if ch == "1":
                Project.add_project(
                    int(input("Project ID: ")),
                    input("Name: "),
                    int(input("Priority: "))
                )
                print("✅ Project added")

            elif ch == "2":
                Project.add_required_skill(
                    int(input("Req ID: ")),
                    int(input("Project ID: ")),
                    input("Skill: "),
                    int(input("Required Level: "))
                )
                print("✅ Skill added")

            elif ch == "3":
                pid = int(input("Project ID: "))
                print("\n--- SKILL GAP REPORT ---")
                for r in SkillGapAnalyzer.analyze(pid):
                    print("Employee:", r[0], "Gap:", r[1])

            elif ch == "4":
                pid = int(input("Project ID: "))
                print("\n--- ALLOCATION REPORT ---")
                for r in SkillGapAnalyzer.allocate_best_employees(pid):
                    print("Allocated Employee:", r[0], "Gap:", r[1])

            elif ch == "5":
                break

        except Exception as e:
            print("❌ Error:", e) # Clearer error output

# MAIN
if __name__ == "__main__":
    try:
        role = login(input("Username: "), input("Password: "))
        print("✅ Login successful")

        if role == "HR":
            hr_menu()
        elif role == "MANAGER":
            manager_menu()
            
    except Exception as e:
        print("❌ Login Failed:", e)