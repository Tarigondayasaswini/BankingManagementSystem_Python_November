SELECT * FROM depoist.customers;
create database depoist;
 use depoist;
CREATE TABLE deposits (
    id INT AUTO_INCREMENT PRIMARY KEY,
    account_no VARCHAR(20),
    deposit_amount DOUBLE,
    deposit_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE customers (
    account_no VARCHAR(20) PRIMARY KEY,
    name VARCHAR(50),
    phone VARCHAR(15),
    email VARCHAR(50),
    age INT,
    city VARCHAR(50),
    address VARCHAR(100),
    occupation VARCHAR(50),
    gender VARCHAR(10),
    pancard VARCHAR(20),
    security_question VARCHAR(100),
    security_answer VARCHAR(100),
    dob DATE,
    guardian_name VARCHAR(50),
    ifsc VARCHAR(20),
    balance DOUBLE
);
use depoist;
select*from customers;