-- CS623 Final Project
-- Database- cs623_project
-- Author: Araba

-- Create Product table
CREATE TABLE Product (
    prodid VARCHAR(10) PRIMARY KEY,
    pname VARCHAR(30),
    price DECIMAL(10,2)
);

-- Create Depot table
CREATE TABLE Depot (
    depid VARCHAR(10) PRIMARY KEY,
    addr VARCHAR(50),
    volume INTEGER
);

-- Create Stock table with reactive constraints
CREATE TABLE Stock (
    prodid VARCHAR(10),
    depid VARCHAR(10),
    quantity INTEGER,

    PRIMARY KEY (prodid, depid),

    FOREIGN KEY (prodid)
        REFERENCES Product(prodid)
        ON DELETE CASCADE
        ON UPDATE CASCADE,

    FOREIGN KEY (depid)
        REFERENCES Depot(depid)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);