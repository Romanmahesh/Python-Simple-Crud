create database evolveit;
-- 1. Courses Table
CREATE TABLE Courses (
    CourseID INT PRIMARY KEY,
    CourseName VARCHAR(100) NOT NULL,
    Duration VARCHAR(50),
    Fee DECIMAL(10,2)
);

-- Insert sample courses
INSERT INTO Courses (CourseID, CourseName, Duration, Fee) VALUES
(1, 'Database Systems', '3 Months', 5000.00),
(2, 'Computer Networks', '4 Months', 6000.00),
(3, 'Data Visualization', '2 Months', 4500.00),
(4, 'Python Programming', '3 Months', 5500.00),
(5, 'IoT Fundamentals', '5 Months', 7000.00);


-- 2. Students Table
CREATE TABLE Students (
    StudentID INT PRIMARY KEY,
    FullName VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    Age INT
);

-- Insert sample students
INSERT INTO Students (StudentID, FullName, Email, Age) VALUES
(101, 'Ram Shrestha', 'ram@example.com', 21),
(102, 'Sita Koirala', 'sita@example.com', 22),
(103, 'Bikash Thapa', 'bikash@example.com', 20),
(104, 'Anita Shahi', 'anita@example.com', 23),
(105, 'Prakash Rai', 'prakash@example.com', 24);


-- 3. Staff Table
CREATE TABLE Staff (
    StaffID INT PRIMARY KEY,
    FullName VARCHAR(100) NOT NULL,
    Address VARCHAR(150),
    Contact VARCHAR(20),
    Email VARCHAR(100) UNIQUE,
    Post VARCHAR(50)
);

-- Insert sample staff
INSERT INTO Staff (StaffID, FullName, Address, Contact, Email, Post) VALUES
(201, 'Krishna Poudel', 'Kathmandu', '9800000001', 'krishna@example.com', 'Professor'),
(202, 'Maya Lama', 'Pokhara', '9800000002', 'maya@example.com', 'Lecturer'),
(203, 'Kiran Sharma', 'Biratnagar', '9800000003', 'kiran@example.com', 'Instructor'),
(204, 'Sunita Thapa', 'Janakpur', '9800000004', 'sunita@example.com', 'Coordinator'),
(205, 'Dipesh Adhikari', 'Butwal', '9800000005', 'dipesh@example.com', 'Assistant Professor');


-- 4. Enrollment Table (links Students, Courses, and Staff)
CREATE TABLE Enrollment (
    EnrollmentID INT PRIMARY KEY,
    StudentID INT,
    CourseID INT,
    StaffID INT,
    EnrollmentDate DATE,
    FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
    FOREIGN KEY (CourseID) REFERENCES Courses(CourseID),
    FOREIGN KEY (StaffID) REFERENCES Staff(StaffID)
);

-- Insert sample enrollments
INSERT INTO Enrollment (EnrollmentID, StudentID, CourseID, StaffID, EnrollmentDate) VALUES
(1001, 101, 1, 201, '2025-01-15'),
(1002, 102, 3, 202, '2025-01-18'),
(1003, 103, 2, 203, '2025-01-20'),
(1004, 104, 4, 205, '2025-01-22'),
(1005, 105, 5, 204, '2025-01-25');
