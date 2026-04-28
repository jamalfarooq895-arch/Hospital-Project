-- Create database if it doesn't exist
IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'hospital_db')
BEGIN
    CREATE DATABASE hospital_db;
END
GO

USE hospital_db;
GO

-- Users Table
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'users')
BEGIN
    CREATE TABLE users (
        id INT IDENTITY(1,1) PRIMARY KEY,
        username VARCHAR(50) UNIQUE NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        role VARCHAR(20) NOT NULL CHECK (role IN ('Admin', 'Doctor', 'Receptionist')),
        created_at DATETIME DEFAULT GETDATE()
    );
END
GO

-- Departments Table
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'departments')
BEGIN
    CREATE TABLE departments (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        description TEXT
    );
END
GO

-- Doctors Table
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'doctors')
BEGIN
    CREATE TABLE doctors (
        id INT IDENTITY(1,1) PRIMARY KEY,
        user_id INT,
        name VARCHAR(100) NOT NULL,
        specialization VARCHAR(100),
        phone VARCHAR(20),
        email VARCHAR(100),
        department_id INT,
        available_days VARCHAR(100),
        timings VARCHAR(100),
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
        FOREIGN KEY (department_id) REFERENCES departments(id) ON DELETE SET NULL
    );
END
GO

-- Patients Table
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'patients')
BEGIN
    CREATE TABLE patients (
        id INT IDENTITY(1,1) PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        age INT,
        gender VARCHAR(10) CHECK (gender IN ('Male', 'Female', 'Other')),
        cnic VARCHAR(20) UNIQUE,
        phone VARCHAR(20),
        blood_group VARCHAR(5),
        address TEXT,
        emergency_contact VARCHAR(20),
        registered_at DATETIME DEFAULT GETDATE()
    );
END
GO

-- Appointments Table
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'appointments')
BEGIN
    CREATE TABLE appointments (
        id INT IDENTITY(1,1) PRIMARY KEY,
        patient_id INT NOT NULL,
        doctor_id INT NOT NULL,
        appointment_date DATE NOT NULL,
        time_slot VARCHAR(20),
        status VARCHAR(20) DEFAULT 'Scheduled' CHECK (status IN ('Scheduled', 'Completed', 'Cancelled')),
        notes TEXT,
        FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
        FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE CASCADE
    );
END
GO

-- Medical Records Table
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'medical_records')
BEGIN
    CREATE TABLE medical_records (
        id INT IDENTITY(1,1) PRIMARY KEY,
        patient_id INT NOT NULL,
        appointment_id INT,
        diagnosis TEXT,
        prescription TEXT,
        test_results TEXT,
        record_date DATE NOT NULL,
        FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
        FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE NO ACTION
    );
END
GO

-- Billing Table
IF NOT EXISTS (SELECT * FROM sys.tables WHERE name = 'billing')
BEGIN
    CREATE TABLE billing (
        id INT IDENTITY(1,1) PRIMARY KEY,
        patient_id INT NOT NULL,
        appointment_id INT,
        consultation_fee DECIMAL(10,2) DEFAULT 0,
        medicine_charges DECIMAL(10,2) DEFAULT 0,
        test_charges DECIMAL(10,2) DEFAULT 0,
        total_amount DECIMAL(10,2),
        status VARCHAR(20) DEFAULT 'Unpaid' CHECK (status IN ('Paid', 'Unpaid')),
        bill_date DATE NOT NULL,
        FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
        FOREIGN KEY (appointment_id) REFERENCES appointments(id) ON DELETE NO ACTION
    );
END
GO
