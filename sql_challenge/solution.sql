CREATE DATABASE cat_sql;

USE cat_sql;


CREATE TABLE Customers(
    id INT PRIMARY KEY,
    name VARCHAR(100) NOT NUll
);


CREATE TABLE Orders (
    id INT PRIMARY KEY,
    customer_id INT,
    total DECIMAL(10, 2) NOT NULL,

    FOREIGN KEY (customer_id) REFERENCES Customers(id)
);

INSERT INTO Customers (id, name)
VALUES
    (1, 'Ahmed'),
    (2, 'Mohamed'),
    (3, 'Ali');

INSERT INTO Orders (id, customer_id, total)
VALUES
    (101, 1, 500.00),
    (102, 2, 750.00),
    (103, 1, 300.00);

-- task
SELECT Orders.id AS order_id, Customers.name AS customer_name, Orders.total AS order_total
FROM Orders
INNER JOIN Customers ON Orders.customer_id == Customers.id