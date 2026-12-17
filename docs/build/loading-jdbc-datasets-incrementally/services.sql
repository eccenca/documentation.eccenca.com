CREATE TABLE services (id INT PRIMARY KEY, ServiceID VARCHAR(20), ServiceName VARCHAR(100), Price DECIMAL(10,2), Currency VARCHAR(3));
INSERT INTO services VALUES
(1,'S-001','Installation',120.00,'EUR'),(2,'S-002','Maintenance',80.00,'EUR'),(3,'S-003','Calibration',95.50,'EUR'),
(4,'S-004','Repair',150.00,'EUR'),(5,'S-005','Inspection',60.00,'EUR'),(6,'S-006','Training',200.00,'EUR'),
(7,'S-007','Consulting',180.00,'EUR'),(8,'S-008','Cleaning',45.00,'EUR'),(9,'S-009','Upgrade',130.00,'EUR'),
(10,'S-010','Diagnostics',75.00,'EUR'),(11,'S-011','Replacement',110.00,'EUR'),(12,'S-012','Support',55.00,'EUR');
