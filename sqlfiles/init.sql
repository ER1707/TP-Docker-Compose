CREATE TABLE utilisateurs (
 id INT AUTO_INCREMENT PRIMARY KEY,
 nom VARCHAR(100),
 email VARCHAR(100)
);

INSERT INTO utilisateurs (nom,email) VALUES
('Alice','alice@test.com'),
('Bob','bob@test.com'),
('Charlie','charlie@test.com'),
('David','david@test.com'),
('Eve','eve@test.com');