import pyodbc
from datetime import datetime
import os

# CONFIGURATION
# We use localhost because Docker is mapping port 1433 to your ThinkPad
conn_str = (
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=localhost;"
    "Database=master;"
    "UID=sa;"
    "PWD=SqlAdmin2026!;"
    "TrustServerCertificate=yes;"
)
db_name = "AdminDB"
backup_dir = "/var/opt/mssql/backups" # Internal container path

def run_admin_maintenance():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    destination = f"{backup_dir}/{db_name}_{timestamp}.bak"

    try:
        # 1. Establish Connection
        # autocommit=True is REQUIRED for BACKUP commands
        conn = pyodbc.connect(conn_str, autocommit=True)
        cursor = conn.cursor()

        print(f"--- Starting AdminDB Maintenance: {datetime.now()} ---")

        # 2. Update/Clean Data (Simulating a real DBA task)
        print(f"Applying logic: Incrementing metrics for Production Servers...")
        cursor.execute(f"USE {db_name}")
        cursor.execute("UPDATE SystemLogs SET Count_A = Count_A + 10 WHERE Target_Server LIKE 'DB-PROD%'")

        # 3. Trigger Full Backup
        print(f"Executing Full Backup to: {destination}")
        cursor.execute(f"BACKUP DATABASE [{db_name}] TO DISK = '{destination}' WITH FORMAT")

        print(f"--- SUCCESS: Backup file created inside container ---")

    except Exception as e:
        print(f"CRITICAL SYSTEM ERROR: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    run_admin_maintenance()