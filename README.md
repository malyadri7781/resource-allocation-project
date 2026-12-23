# Resource Allocation and Management System

A Python-based application designed to simplify employee skill management and project resource planning. The system helps HR teams and project managers manage employee information, maintain skill records, define project requirements, and identify suitable employees based on skill-gap analysis.

## Overview

Managing employees and assigning suitable resources to projects can be challenging when employee skills and project requirements are maintained manually.

The Resource Allocation and Management System addresses this problem by providing a centralized platform for managing employee skills and project requirements. It uses Oracle Database to store organizational information and SQL queries to analyze skill gaps between employees and project requirements.

 Key Features

- User Authentication: Login functionality for authorized HR and Manager users.
- Employee Management: Add and maintain employee records.
- Skill Management: Add and update employee skills and proficiency levels.
- Project Management: Create projects and define their required skills.
- Skill-Gap Analysis: Compare employee skill levels with project requirements.
- Candidate Identification: Identify employees with comparatively smaller skill gaps for project consideration.
- Employee Reports: Retrieve and display employee skill information.
- Database Management: Store and manage organizational data using Oracle Database.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Database | Oracle Database 23ai |
| Database Connectivity | Python `oracledb` |
| Web Framework | Flask |
| GUI Framework | Tkinter |
| Query Language | SQL |
| Version Control | Git and GitHub |

## Project Structure


resource-allocation-project/
│
└── project 2/
    │
    ├── analyzer.py       # Skill-gap analysis and candidate identification
    ├── app.py            # Flask application
    ├── auth.py            # Authentication and password hashing
    ├── db.py              # Oracle database connection
    ├── db.sql             # Database schema and initial data
    ├── employee.py        # Employee and skill management
    ├── gui_app.py         # Tkinter GUI application
    ├── main.py            # Command-line application
    ├── project.py         # Project and skill requirement management
    └── reports.py         # Employee skill reports


## Database Design

The application uses Oracle Database with the following tables:

| Table | Purpose |
|---|---|
| USERS | Stores user authentication information |
| EMPLOYEES | Maintains employee details |
| EMPLOYEE_SKILLS | Stores employee skills and proficiency levels |
| PROJECTS | Maintains project information |
| PROJECT_SKILLS | Stores project-specific skill requirements |
| TRAINING_CATALOG | Maintains training-related information |
| PROJECT_ALLOCATIONS | Stores project allocation records |

## How It Works

1. **User Login:** HR or Manager logs into the system.
2. **Employee Management:** HR adds employee details and updates their skills.
3. **Project Management:** Managers create projects and specify required skills.
4. **Skill Analysis:** The system compares employee proficiency levels against project requirements.
5. **Candidate Identification:** Employees with smaller skill gaps are identified for consideration.
6. **Reports:** Employee skill information can be retrieved for management purposes.

## Skill-Gap Analysis

The system uses SQL queries to calculate the difference between required project skill levels and existing employee skill levels.

Basic concept:


Skill Gap = Required Skill Level - Employee Skill Level


A smaller skill gap indicates a closer match between an employee's existing skills and a project's requirements.

## Installation and Setup

### 1. Clone the Repository
git clone https://github.com/malyadri7781/resource-allocation-project.git

### 2. Navigate to the Project Directory

cd resource-allocation-project
cd "project 2"

### 3. Create a Virtual Environment

python -m venv .venv
Activate it on Windows:
.venv\Scripts\activate


### 4. Install Dependencies

pip install flask oracledb


### 5. Configure Oracle Database

- Install and configure Oracle Database 23ai.
- Create or configure a database user.
- Execute the `db.sql` script to create the required tables.
- Configure the database connection settings in `db.py`.


### 6. Run the Application

For the command-line application:
python main.py


For the Flask application:
python app.py


For the Tkinter application:
python gui_app.py


## Learning Outcomes

Through this project, I gained practical experience in:

- Python application development and modular programming.
- Relational database design and Oracle SQL.
- Database connectivity using Python.
- Employee and project data management.
- Authentication and role-based workflows.
- SQL-based skill-gap analysis.
- Git and GitHub for source code management.

## Future Enhancements

- Implement complete automated employee allocation.
- Include employee availability and workload constraints.
- Introduce advanced employee-project matching algorithms.
- Improve authentication with secure password hashing.
- Develop comprehensive management dashboards.
- Add automated testing and reporting capabilities.

## Author

**Thumati Malyadri**

GitHub: [@malyadri7781](https://github.com/malyadri7781)
