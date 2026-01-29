-- create_warehouse_tables.sql

-- Create warehouse schema
CREATE SCHEMA IF NOT EXISTS warehouse;

-- Warehouse dimension tables
CREATE TABLE IF NOT EXISTS warehouse.Dim_Product (
    Product_Key INT AUTOINCREMENT PRIMARY KEY,
    Product_ID VARCHAR(50),
    Product_Name VARCHAR(255),
    Category VARCHAR(100),
    Price DECIMAL(10, 2),
    Effective_Date DATE DEFAULT CURRENT_DATE,
    Expiry_Date DATE DEFAULT TO_DATE('9999-12-31', 'YYYY-MM-DD'),
    Current_Indicator BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS warehouse.Dim_Store (
    Store_Key INT AUTOINCREMENT PRIMARY KEY,
    Store_ID VARCHAR(50),
    Store_Name VARCHAR(255),
    Location VARCHAR(255),
    Effective_Date DATE DEFAULT CURRENT_DATE,
    Expiry_Date DATE DEFAULT TO_DATE('9999-12-31', 'YYYY-MM-DD'),
    Current_Indicator BOOLEAN DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS warehouse.Dim_Customer (
    Customer_Key INT AUTOINCREMENT PRIMARY KEY,
    Customer_ID VARCHAR(50),
    Name VARCHAR(255),
    Email VARCHAR(255),
    Phone VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS warehouse.Dim_Supplier (
    Supplier_Key INT AUTOINCREMENT PRIMARY KEY,
    Supplier_ID VARCHAR(50),
    Name VARCHAR(255),
    Contact_Email VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS warehouse.Dim_Date (
    Date_Key INT PRIMARY KEY,
    Date DATE,
    Day INT,
    Month INT,
    Quarter INT,
    Year INT
);

CREATE TABLE IF NOT EXISTS warehouse.Dim_Return_Reason (
    Return_Reason_Key INT PRIMARY KEY,
    Reason_Description VARCHAR(255)
);

-- Warehouse fact tables
CREATE TABLE IF NOT EXISTS warehouse.Fact_Sales (
    Sale_ID INT AUTOINCREMENT PRIMARY KEY,
    Date DATE,
    Product_ID VARCHAR(50),
    Store_ID VARCHAR(50),
    Customer_ID VARCHAR(50),
    Sales_Amount DECIMAL(10, 2),
    Quantity_Sold INT
);

CREATE TABLE IF NOT EXISTS warehouse.Fact_Inventory (
    Inventory_ID INT AUTOINCREMENT PRIMARY KEY,
    Date DATE,
    Store_ID VARCHAR(50),
    Product_ID VARCHAR(50),
    Stock_Level INT
);

CREATE TABLE IF NOT EXISTS warehouse.Fact_Returns (
    Return_ID INT AUTOINCREMENT PRIMARY KEY,
    Date DATE,
    Product_ID VARCHAR(50),
    Store_ID VARCHAR(50),
    Return_Reason VARCHAR(255),
    Return_Amount DECIMAL(10, 2),
    Quantity_Returned INT
);
