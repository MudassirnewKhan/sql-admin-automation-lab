🛠️ SQL Admin Lab: Containerized Automation & ETL

A production-ready database management environment running SQL Server 2025 on Ubuntu 26.04 using Docker. This project automates the ingestion of retail datasets and performs scheduled maintenance using Python.

🚀 Key Features
Containerized Infrastructure: Fully isolated SQL Server environment using Docker.

Automated ETL: Python-based pipeline that ingests raw .csv data into relational SQL tables.

Proactive Maintenance: A Python tool (backup_tool.py) that updates system metrics and triggers full database backups.

"Ghost Admin" Scheduling: Integrated System-level Cron jobs to ensure 100% hands-off daily backups.

🏗️ Architecture
Host OS: Ubuntu 26.04 (ThinkPad E15 Gen 2)

Container: Microsoft SQL Server 2025

Language: Python 3.x

Driver: ODBC Driver 18 for SQL Server

Libraries: pyodbc, pandas

📂 Project Structure
Plaintext
.
├── backup_tool.py      # Python logic for DB updates & backups
├── google_data.csv     # Raw source data for ingestion
├── cron_log.txt        # Automated execution logs
└── README.md           # Project documentation
🛠️ Installation & Usage
1. Start the Environment
Bash
sudo docker start sql_admin_lab
2. Manual Backup Execution
To run the maintenance script inside the container:

Bash
sudo docker exec -it sql_admin_lab python3 /var/opt/mssql/backup_tool.py
3. Automation Setup
The project uses a Root Crontab to handle backups at 02:00 AM daily:

Bash
# View active schedule
sudo crontab -l