-- 1. Setup the Admin Database
IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'AdminDB')
    CREATE DATABASE AdminDB;
GO

USE AdminDB;
GO

-- 2. Create the Log Table
IF OBJECT_ID('SystemLogs', 'U') IS NOT NULL DROP TABLE SystemLogs;
CREATE TABLE SystemLogs (
    LogDate DATE,
    QueryType NVARCHAR(100),
    Count_A INT,
    Count_B INT,
    Target_Server NVARCHAR(50)
);
GO

-- 3. Import the CSV Data
BULK INSERT SystemLogs
FROM '/var/opt/mssql/google_data.csv'
WITH (FORMAT = 'CSV', FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '\n');
GO

-- 4. Admin Dashboard Query
SELECT name as DB_Name, state_desc, recovery_model_desc FROM sys.databases WHERE name = 'AdminDB';
SELECT TOP 5 * FROM SystemLogs;