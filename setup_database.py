import sqlite3

def create_database():
    conn = sqlite3.connect("company.db")
    cursor = conn.cursor()

    # Create Employees table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY,
            name TEXT,
            department TEXT,
            role TEXT,
            salary INTEGER,
            city TEXT,
            join_date TEXT
        )
    """)

    # Create Projects table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY,
            project_name TEXT,
            department TEXT,
            status TEXT,
            budget INTEGER,
            start_date TEXT,
            end_date TEXT
        )
    """)

    # Create Sales table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY,
            product TEXT,
            category TEXT,
            quantity INTEGER,
            revenue INTEGER,
            sale_date TEXT,
            region TEXT
        )
    """)

    # Insert Employees
    employees = [
        (1, "Alice Johnson", "Data Engineering", "Data Engineer", 75000, "Chennai", "2023-01-15"),
        (2, "Bob Smith", "Software Development", "Python Developer", 70000, "Bangalore", "2022-06-01"),
        (3, "Carol White", "Data Engineering", "ETL Developer", 72000, "Chennai", "2023-03-10"),
        (4, "David Brown", "Analytics", "Data Analyst", 65000, "Mumbai", "2021-09-20"),
        (5, "Eva Green", "Software Development", "Full Stack Developer", 80000, "Hyderabad", "2022-11-05"),
        (6, "Frank Lee", "Data Engineering", "Snowflake Developer", 78000, "Chennai", "2023-07-01"),
        (7, "Grace Kim", "Analytics", "Business Analyst", 68000, "Pune", "2022-04-15"),
        (8, "Henry Wilson", "Software Development", "Backend Developer", 73000, "Bangalore", "2021-12-01"),
        (9, "Iris Chen", "HR", "HR Manager", 60000, "Mumbai", "2020-08-10"),
        (10, "Jack Davis", "Finance", "Finance Analyst", 67000, "Delhi", "2022-01-20")
    ]
    cursor.executemany("INSERT OR IGNORE INTO employees VALUES (?,?,?,?,?,?,?)", employees)

    # Insert Projects
    projects = [
        (1, "Weather ETL Pipeline", "Data Engineering", "Completed", 50000, "2025-01-01", "2025-03-31"),
        (2, "HR Portal Redesign", "Software Development", "In Progress", 80000, "2025-04-01", "2025-08-31"),
        (3, "Sales Analytics Dashboard", "Analytics", "Completed", 35000, "2024-10-01", "2025-01-31"),
        (4, "Snowflake Migration", "Data Engineering", "In Progress", 120000, "2025-03-01", "2025-09-30"),
        (5, "Mobile App Development", "Software Development", "Planned", 90000, "2025-08-01", "2026-01-31"),
        (6, "Finance Reporting Tool", "Finance", "Completed", 40000, "2024-08-01", "2024-12-31"),
        (7, "Customer Segmentation", "Analytics", "In Progress", 55000, "2025-05-01", "2025-10-31")
    ]
    cursor.executemany("INSERT OR IGNORE INTO projects VALUES (?,?,?,?,?,?,?)", projects)

    # Insert Sales
    sales = [
        (1, "Laptop", "Electronics", 50, 2500000, "2025-01-15", "South"),
        (2, "Mobile Phone", "Electronics", 120, 1800000, "2025-01-20", "North"),
        (3, "Desk Chair", "Furniture", 30, 450000, "2025-02-05", "East"),
        (4, "Laptop", "Electronics", 45, 2250000, "2025-02-10", "West"),
        (5, "Monitor", "Electronics", 80, 1200000, "2025-03-01", "South"),
        (6, "Keyboard", "Electronics", 200, 400000, "2025-03-15", "North"),
        (7, "Office Table", "Furniture", 25, 375000, "2025-04-01", "East"),
        (8, "Mobile Phone", "Electronics", 100, 1500000, "2025-04-10", "West"),
        (9, "Laptop", "Electronics", 60, 3000000, "2025-05-01", "South"),
        (10, "Monitor", "Electronics", 90, 1350000, "2025-05-15", "North")
    ]
    cursor.executemany("INSERT OR IGNORE INTO sales VALUES (?,?,?,?,?,?,?)", sales)

    conn.commit()
    conn.close()
    print("Database created successfully!")
    print("Tables: employees, projects, sales")

if __name__ == "__main__":
    create_database()